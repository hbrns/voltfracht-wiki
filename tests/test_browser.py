#!/usr/bin/env python3
"""Browser-level regression tests for the Voltfracht Wiki (playwright).

The static tests in test_site.py assert on the built HTML, but the language
switcher is ultimately resolved by theme JS at click time (the bundle's
setupAlternate intercepts clicks on links under a head
`link[rel=alternate][hreflang]` URL and falls back to that href when the
sitemap lookup misses). Only a real browser proves the click lands on the
same page in the other language.

Regression covered (reported 2026-11-30): clicking "Deutsch" on
/voltfracht-wiki/en/02-mechanics/freight-exchange/ ended up at
/voltfracht-wiki/de/ (language root) instead of
/voltfracht-wiki/de/02-mechanics/freight-exchange/.

Setup (once):  .venv/bin/pip install -U -r requirements.txt   # installs playwright
               .venv/bin/playwright install chromium            # browser binary
Run:           .venv/bin/python -m unittest discover -s tests -v
The test FAILS with install instructions when playwright or the chromium
browser is missing - it never skips silently and never uses another browser.
"""

import os
import shutil
import socket
import sys
import tempfile
import threading
import unittest
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_site import SITE, build_site

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREFIX = "/voltfracht-wiki/"  # serve site/ under this path, like GitHub Pages

SWITCH_CASES = [
    ("en/02-mechanics/freight-exchange/", "de"),
    ("en/05-fleet/drivers/", "de"),
    ("de/02-mechanics/deals/", "en"),
    ("de/08-references/changelog/", "en"),
]


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


class BrowserLanguageSwitchTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError as e:
            raise RuntimeError(
                "playwright is not installed - run: "
                ".venv/bin/pip install -U -r requirements.txt") from e
        build_site()
        cls.tmp = tempfile.mkdtemp(prefix="voltfracht-wiki-test-")
        os.symlink(SITE, os.path.join(cls.tmp, "voltfracht-wiki"))
        port = free_port()
        handler = lambda *a, **kw: SimpleHTTPRequestHandler(
            *a, directory=cls.tmp, **kw)
        cls.httpd = ThreadingHTTPServer(("127.0.0.1", port), handler)
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()
        cls.base = f"http://127.0.0.1:{port}{PREFIX}"
        cls.pw = sync_playwright().start()
        try:
            cls.browser = cls.pw.chromium.launch(args=["--no-sandbox"])
        except Exception as e:
            raise RuntimeError(
                "playwright chromium browser is not installed - run: "
                ".venv/bin/playwright install chromium") from e
        cls.context = cls.browser.new_context()

    @classmethod
    def tearDownClass(cls):
        try:
            cls.context.close()
            cls.browser.close()
            cls.pw.stop()
            cls.httpd.shutdown()
            shutil.rmtree(cls.tmp, ignore_errors=True)
        except Exception:
            pass

    def test_language_switch_keeps_page_path(self):
        for path, other in SWITCH_CASES:
            with self.subTest(page=path, switch_to=other):
                page = self.context.new_page()
                page.goto(self.base + path, wait_until="networkidle",
                          timeout=30000)
                # click the switcher entry for the other language
                page.evaluate(
                    "document.querySelector("
                    f"'a.md-select__link[hreflang=\"{other}\"]').click()")
                page.wait_for_timeout(2500)
                rest = path.split("/", 1)[1]  # strip the source-language segment
                expected = self.base + other + "/" + rest
                self.assertEqual(
                    page.url.rstrip("/") + "/", expected,
                    f"switching to {other} on {path} landed on {page.url}, "
                    f"expected {expected}")
                page.close()

    def test_user_sequence_nav_clicks_and_language_roundtrip(self):
        """Full user sequence (reported failing 2026-11-30): from the root,
        click a left-nav entry, switch language via the header, click another
        nav entry, switch back. Every step must keep the page path.

        Root causes fixed by docs/assets/javascripts/no-alternate-intercept.js:
        the theme's setupAlternate hijacked every click into a language tree
        to the language root (its per-prefix sitemap.xml lookup 404s), and the
        header switcher href goes stale after instant navigation because the
        header is not swapped - the polyfill recomputes it at click time.
        """
        page = self.context.new_page()
        page.goto(self.base, wait_until="networkidle", timeout=30000)
        self.assertEqual(page.url.rstrip("/") + "/", self.base)

        def nav_click(text):
            page.evaluate(
                """t => {
                     const a = [...document.querySelectorAll(
                       'nav.md-nav--primary a.md-nav__link')]
                       .find(x => x.textContent.includes(t));
                     if (a) a.click();
                   }""", text)
            page.wait_for_timeout(2000)

        def switch_lang(lang):
            page.evaluate(
                f"document.querySelector("
                f"'a.md-select__link[hreflang=\"{lang}\"]').click()")
            page.wait_for_timeout(2500)

        nav_click("Häufige Fragen")
        self.assertEqual(page.url.rstrip("/") + "/", self.base + "de/90-faq/")
        nav_click("Häufige Fragen")  # clicking again stays on the same page
        self.assertEqual(page.url.rstrip("/") + "/", self.base + "de/90-faq/")
        switch_lang("en")
        self.assertEqual(page.url.rstrip("/") + "/", self.base + "en/90-faq/")
        # the section link is labelled with the dir name, so "Getting
        # Started" first matches the overview page ("... Getting Started
        # Guide") inside the 01-getting-started section
        nav_click("Getting Started")
        self.assertEqual(page.url.rstrip("/") + "/",
                         self.base + "en/01-getting-started/overview/")
        switch_lang("de")
        self.assertEqual(page.url.rstrip("/") + "/",
                         self.base + "de/01-getting-started/overview/")
        page.close()

    def test_content_crosslink_toc_anchor_footer_and_back(self):
        """Remaining interactive surface: an in-content cross-link, a TOC
        anchor link, the footer pager (must stay in-language), and the
        browser back button after instant navigation."""
        page = self.context.new_page()

        # in-content cross-link on de/90-faq (links to another de page)
        page.goto(self.base + "de/90-faq/", wait_until="networkidle", timeout=30000)
        href = page.evaluate(
            """() => {
                 // note: the theme rewrites link hrefs to absolute URLs at
                 // runtime, so match on the resolved URL, not the raw attr
                 const a = [...document.querySelectorAll('article a[href]')]
                   .find(x => {
                     if (x.closest('.md-content__button')) return false;
                     try {
                       const u = new URL(x.getAttribute('href'), location.href);
                       return u.origin === location.origin
                              && u.pathname.includes('/de/')
                              && !u.pathname.endsWith('/de/90-faq/')
                              && !u.pathname.includes('#');
                     } catch (e) { return false; }
                   });
                 if (a) { a.click(); return a.getAttribute('href'); } return null; }""")
        self.assertIsNotNone(href, "no in-content cross-link found on de/90-faq")
        page.wait_for_timeout(2000)
        self.assertIn("/de/", page.url)
        self.assertNotIn("/en/", page.url)
        self.assertNotEqual(page.url.rstrip("/") + "/", self.base + "de/90-faq/")

        # back button returns to the FAQ page after instant navigation
        page.go_back()
        page.wait_for_timeout(2000)
        self.assertEqual(page.url.rstrip("/") + "/", self.base + "de/90-faq/")

        # TOC anchor click on the changelog (long page)
        page.goto(self.base + "de/08-references/changelog/",
                  wait_until="networkidle", timeout=30000)
        clicked = page.evaluate(
            """() => {
                 const a = document.querySelector(
                   'nav.md-nav--secondary a[href*="#"], aside a[href*="#"], .md-sidebar--secondary a[href*="#"]');
                 if (a) { a.click(); return a.getAttribute('href'); } return null; }""")
        if clicked:
            page.wait_for_timeout(1500)
            self.assertIn("#", page.url)
            self.assertTrue(page.url.startswith(
                self.base + "de/08-references/changelog/"))

        # footer pager stays in-language: on de/02-mechanics/deals the next
        # footer link must be another de page; on the last de page
        # (de/90-faq/ — a dir, so it sorts after 08-references; top-level
        # FILES would sort before the dirs) there must be NO next link at all
        page.goto(self.base + "de/02-mechanics/deals/", wait_until="networkidle",
                  timeout=30000)
        nxt = page.evaluate(
            """() => { const a = document.querySelector('a.md-footer__link--next');
                 if (a) { a.click(); return true; } return false; }""")
        if nxt:
            page.wait_for_timeout(2000)
            self.assertIn("/de/", page.url, "footer next crossed language")
        page.goto(self.base + "de/90-faq/", wait_until="networkidle",
                  timeout=30000)
        has_next = page.evaluate(
            "() => !!document.querySelector('a.md-footer__link--next')")
        self.assertFalse(has_next,
                         "last de page must not offer a next link into en/")
        page.close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
