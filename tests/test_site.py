#!/usr/bin/env python3
"""Regression tests for the Voltfracht Wiki build.

Run from the repo root:

    .venv/bin/python -m unittest discover -s tests -v
    # or directly:
    .venv/bin/python tests/test_site.py

The suite builds site/ once (`zensical build --clean`) and then asserts on the
generated HTML. Stdlib only - no extra test dependencies.

Covered regressions (2026-11-30):
- language switch on a sub-page must keep the path (the theme JS resolves
  switch clicks from <link rel="alternate" hreflang> in <head> and falls back
  to that href, so head alternates AND the header switcher must both be
  page-aware - previously they pointed at the language root on sub-pages)
- sidebar nav shows only the current language's tree (root index shows both)
- prev/next links on every page (requires `nav` to stay undefined in
  zensical.toml so nav is auto-generated)
- header nav contains no external links (the old nav block was removed)
- toc.follow + header.autohide enabled in the theme config
- all internal markdown links resolve
"""

import json
import os
import posixpath
import re
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
DOCS = os.path.join(ROOT, "docs")
ZENSICAL = os.path.join(ROOT, ".venv", "bin", "zensical")
BASE = "/voltfracht-wiki/"  # path prefix of site_url

LANGS = ("de", "en")


def build_site():
    r = subprocess.run([ZENSICAL, "build", "--clean"], cwd=ROOT,
                       capture_output=True, text=True)
    out = r.stdout + r.stderr
    if r.returncode != 0:
        raise AssertionError(f"zensical build failed:\n{out}")
    if "No issues found" not in out:
        raise AssertionError(f"zensical build reported issues:\n{out}")


def iter_pages():
    """Yield (site-relative path, page URL) for every built HTML page."""
    for dirpath, _, files in os.walk(SITE):
        for f in files:
            if not f.endswith(".html"):
                continue
            rel = os.path.relpath(os.path.join(dirpath, f), SITE)
            if rel.endswith("index.html"):
                url = BASE + rel[: -len("index.html")]
            else:
                url = BASE + rel
            yield rel, url


def read_page(rel):
    with open(os.path.join(SITE, rel), encoding="utf-8") as fh:
        return fh.read()


def extract_primary_nav(html):
    """Return the full <nav class="md-nav md-nav--primary">...</nav> block,
    nesting-aware (sections contain nested <nav> elements)."""
    i = html.find('<nav class="md-nav md-nav--primary"')
    if i < 0:
        return None
    depth = 0
    for m in re.finditer(r"<nav\b|</nav>", html[i:]):
        depth += 1 if m.group(0).startswith("<nav") else -1
        if depth == 0:
            return html[i : i + m.end()]
    return html[i:]


def nav_link_hrefs(html):
    block = extract_primary_nav(html)
    if block is None:
        return []
    hrefs = re.findall(r'<a href="([^"]+)"[^>]*class="[^"]*md-nav__link', block)
    hrefs += [b for a, b in re.findall(
        r'class="[^"]*md-nav__link[^"]*"[^>]*href="([^"]+)"', block)]
    return hrefs


def resolve(href, page_url):
    if href.startswith(("http:", "https:", "mailto:", "#")):
        return None
    r = posixpath.normpath(posixpath.join(page_url, href)).strip("/")
    if r == "voltfracht-wiki" or r == "":
        return BASE
    if r.startswith("voltfracht-wiki/"):
        r = r[len("voltfracht-wiki/"):]
    return BASE + r


def head_alternates(html):
    """hreflang alternates from <head>: list of (href, lang)."""
    return re.findall(
        r'<link rel="alternate" href="([^"]+)" hreflang="([a-z-]+)"', html)


def switcher_links(html):
    """Header language-switcher links: list of (href, lang)."""
    return [(m.group(1), m.group(2)) for m in re.finditer(
        r'<a href="([^"]+)" hreflang="([a-z-]+)" class="md-select__link"', html)]


def lang_of(url):
    """'de' / 'en' if the page URL is inside a language tree, else None."""
    for lang in LANGS:
        if url == BASE + lang + "/" or url.startswith(BASE + lang + "/"):
            return lang
    return None


def counterpart(url, lang):
    """URL of the same page under language tree `lang`."""
    cur = lang_of(url)
    rest = url[len(BASE + cur + "/"):] if cur else ""
    return BASE + lang + "/" + rest


class SiteTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        build_site()
        cls.pages = dict(iter_pages())

    # -- helpers -----------------------------------------------------------

    def sub_pages(self, lang):
        """All pages inside the given language tree (incl. its index)."""
        return [(rel, url) for rel, url in self.pages.items()
                if lang_of(url) == lang]

    # -- build / config ----------------------------------------------------

    def test_features_enabled(self):
        html = read_page("de/index.html")
        m = re.search(
            r'<script id="__config" type="application/json">(.*?)</script>',
            html, flags=re.S)
        self.assertIsNotNone(m, "__config script missing")
        cfg = json.loads(m.group(1))
        for feat in ("toc.follow", "header.autohide", "navigation.footer"):
            self.assertIn(feat, cfg["features"])

    # -- regression: language switch keeps the page path -------------------

    def test_head_alternates_page_aware(self):
        """Regression: on sub-pages, <link rel=alternate hreflang> must point
        at the same page in the other language, not the language root. The
        theme JS falls back to these hrefs when resolving switch clicks."""
        checked = 0
        for rel, url in self.pages.items():
            lang = lang_of(url)
            if lang is None:
                continue  # root index / 404 keep the roots
            html = read_page(rel)
            alts = dict((l, h) for h, l in head_alternates(html))
            for other in LANGS:
                self.assertIn(other, alts, f"{rel}: no hreflang={other} head link")
                self.assertEqual(
                    alts[other], counterpart(url, other),
                    f"{rel}: head alternate for {other} is {alts[other]}, "
                    f"expected {counterpart(url, other)}")
            checked += 1
        self.assertGreater(checked, 10, "expected many language sub-pages")

    def test_switcher_page_aware_and_matches_head(self):
        """The header switcher must offer the counterpart page, and its href
        must equal the head alternate href (the JS fallback target)."""
        for rel, url in self.pages.items():
            lang = lang_of(url)
            if lang is None:
                continue
            html = read_page(rel)
            switch = dict((l, h) for h, l in switcher_links(html))
            alts = dict((l, h) for h, l in head_alternates(html))
            for other in LANGS:
                self.assertEqual(switch.get(other), counterpart(url, other),
                                 f"{rel}: switcher {other} wrong")
                self.assertEqual(switch.get(other), alts.get(other),
                                 f"{rel}: switcher/head mismatch for {other} "
                                 "(JS fallback would diverge)")

    def test_language_index_pages_use_roots(self):
        for rel, url in [("index.html", BASE), ("404.html", BASE + "404.html"),
                         ("de/index.html", BASE + "de/"),
                         ("en/index.html", BASE + "en/")]:
            html = read_page(rel)
            alts = dict((l, h) for h, l in head_alternates(html))
            for other in LANGS:
                self.assertEqual(alts[other], BASE + other + "/",
                                 f"{rel}: root page alternate for {other}")

    # -- nav shows only the current language --------------------------------

    def test_nav_single_language_on_subpages(self):
        for lang in LANGS:
            pages = self.sub_pages(lang)
            self.assertGreater(len(pages), 5)
            for rel, url in pages:
                hrefs = [resolve(h, url) for h in nav_link_hrefs(read_page(rel))]
                hrefs = [h for h in hrefs if h]
                tops = {h[len(BASE):].split("/")[0] if h != BASE else "(home)"
                        for h in hrefs}
                other = "en" if lang == "de" else "de"
                self.assertNotIn(other, tops,
                                 f"{rel}: nav shows the other language ({other})")
                self.assertIn(lang, tops, f"{rel}: nav misses own language")

    def test_nav_root_index_shows_both_languages(self):
        for rel in ("index.html", "404.html"):
            url = self.pages[rel]
            tops = {resolve(h, url) for h in nav_link_hrefs(read_page(rel))}
            tops = {t[len(BASE):].split("/")[0] for t in tops if t and t != BASE}
            self.assertIn("de", tops, f"{rel}: nav misses de")
            self.assertIn("en", tops, f"{rel}: nav misses en")

    def test_nav_language_labels_are_full_names(self):
        """Left nav top-level language sections must read "Deutsch"/"English"
        (from the alternate names), not the capitalized dir names "De"/"En"."""
        for rel, url in self.pages.items():
            lang = lang_of(url)
            block = extract_primary_nav(read_page(rel))
            self.assertIsNotNone(block, rel)
            self.assertNotRegex(block, r">\s*De\s*<|>\s*En\s*<",
                                f"{rel}: bare dir label in nav")
            if lang is None:  # root index / 404 show both
                self.assertIn("Deutsch", block, rel)
                self.assertIn("English", block, rel)
            elif lang == "de":
                self.assertIn("Deutsch", block, rel)
                self.assertNotIn("English", block, rel)
            else:
                self.assertIn("English", block, rel)
                self.assertNotIn("Deutsch", block, rel)

    def test_left_nav_mirrors_docs_tree(self):
        """The left sidebar nav must exist on every page and its entries under
        the current language must exactly mirror the docs/<lang>/ tree
        (dirs and top-level .md files; index.md is the section link itself)."""
        for lang in LANGS:
            lang_docs = os.path.join(DOCS, lang)
            expected = set()
            for entry in os.listdir(lang_docs):
                full = os.path.join(lang_docs, entry)
                if os.path.isdir(full):
                    expected.add(entry)
                elif entry.endswith(".md") and entry != "index.md":
                    expected.add(entry[: -len(".md")])
            pages = self.sub_pages(lang)
            self.assertGreater(len(pages), 5)
            for rel, url in pages:
                html = read_page(rel)
                self.assertIsNotNone(extract_primary_nav(html),
                                     f"{rel}: no primary (left) nav rendered")
                tops = set()
                for h in nav_link_hrefs(html):
                    r = resolve(h, url)
                    if r and r.startswith(BASE + lang + "/"):
                        tops.add(r[len(BASE + lang + "/"):].split("/")[0])
                self.assertEqual(
                    tops, expected,
                    f"{rel}: left nav entries under {lang}/ = {sorted(tops)}, "
                    f"docs/{lang}/ tree = {sorted(expected)}")

    # -- nav must stay auto-generated (prev/next on every page) ------------

    def test_prev_next_present(self):
        for rel in ("de/02-mechanics/deals/index.html",
                    "en/05-fleet/drivers/index.html"):
            html = read_page(rel)
            self.assertIn('rel="prev"', html, rel)
            self.assertIn('rel="next"', html, rel)

    def test_prev_next_never_cross_language(self):
        """Footer pager and head rel=prev/next must never jump into the other
        language tree (sidebar nav is single-language since the nav.html
        override; the boundary link is suppressed via footer/base overrides)."""
        footer_re = re.compile(
            r'href="([^"]+)"[^>]*class="md-footer__link md-footer__link--(?:prev|next)"'
            r'|class="md-footer__link md-footer__link--(?:prev|next)"[^>]*href="([^"]+)"')
        for rel, url in self.pages.items():
            lang = lang_of(url)
            if lang is None:
                continue
            other = "en" if lang == "de" else "de"
            html = read_page(rel)
            hrefs = [m.group(1) or m.group(2) for m in footer_re.finditer(html)]
            hrefs += re.findall(r'<link rel="(?:prev|next)" href="([^"]+)"', html)
            for h in hrefs:
                r = resolve(h, url)
                self.assertIsNotNone(r, f"{rel}: unresolvable {h}")
                self.assertNotIn(f"/{other}/", r,
                                 f"{rel}: prev/next crosses into {other}: {h}")

    def test_header_nav_has_no_external_links(self):
        """Regression: the 4 external app-store links were removed from nav."""
        for rel in ("de/index.html", "en/02-mechanics/deals/index.html"):
            for h in nav_link_hrefs(read_page(rel)):
                self.assertFalse(h.startswith(("http:", "https:")),
                                 f"{rel}: external link in nav: {h}")

    # -- content links ------------------------------------------------------

    def test_internal_markdown_links_resolve(self):
        link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
        broken = []
        for dirpath, _, files in os.walk(DOCS):
            for f in files:
                if not f.endswith(".md"):
                    continue
                p = os.path.join(dirpath, f)
                with open(p, encoding="utf-8") as fh:
                    text = fh.read()
                for m in link_re.finditer(text):
                    target = m.group(1).split("#")[0].strip()
                    if not target or target.startswith(
                            ("http://", "https://", "mailto:")):
                        continue
                    if not os.path.exists(
                            os.path.normpath(os.path.join(dirpath, target))):
                        broken.append(f"{os.path.relpath(p, DOCS)} -> {target}")
        self.assertEqual(broken, [], f"broken internal links: {broken}")

    def test_built_internal_links_and_anchors_resolve(self):
        """Cross links in the RENDERED html: every internal <a href> on every
        built page must resolve to an existing built file, and #fragments must
        exist as id/name in the target page."""
        a_re = re.compile(r'<a href="([^"]+)"')
        broken = []
        checked = 0
        for rel, url in self.pages.items():
            html = read_page(rel)
            for m in a_re.finditer(html):
                href = m.group(1)
                if href.startswith(("http:", "https:", "mailto:", "#", "data:",
                                    "tel:")):
                    continue
                checked += 1
                target_url, _, frag = href.partition("#")
                r = resolve(target_url, url)
                if r is None:
                    continue
                rel_path = r[len(BASE):]
                if rel_path == "":
                    target_file = os.path.join(SITE, "index.html")
                elif rel_path.endswith("/"):
                    target_file = os.path.join(SITE, rel_path, "index.html")
                elif rel_path.endswith(".html"):
                    target_file = os.path.join(SITE, rel_path)
                else:
                    target_file = os.path.join(SITE, rel_path, "index.html")
                if not os.path.exists(target_file):
                    broken.append(f"{rel}: {href} -> no built file {target_file}")
                    continue
                if frag:
                    with open(target_file, encoding="utf-8") as fh:
                        t = fh.read()
                    if f'id="{frag}"' not in t and f'name="{frag}"' not in t:
                        broken.append(
                            f"{rel}: {href} -> anchor #{frag} missing in "
                            f"{os.path.relpath(target_file, SITE)}")
        self.assertGreater(checked, 100)
        self.assertEqual(broken, [], f"broken rendered links: {broken[:20]}")

    def test_store_links_present(self):
        for rel in ("de/01-getting-started/overview/index.html",
                    "en/01-getting-started/overview/index.html",
                    "de/index.html", "en/index.html"):
            html = read_page(rel)
            self.assertIn("https://apps.apple.com/app/id6795641452", html, rel)
            self.assertIn(
                "https://play.google.com/store/apps/details?id=com.voltfracht.app",
                html, rel)

    # -- overrides must stay aligned with the installed theme ---------------

    @staticmethod
    def _strip_override_regions(text):
        """Remove the region our override changes: the prev/next head-link
        guard and the alternate block (in that order in base.html), i.e.
        everything from the first of those markers to the favicon marker."""
        markers = ["{% if page.previous_page %}", "{#- prev/next head links",
                   "{% if config.extra.alternate is iterable %}"]
        starts = [text.index(m) for m in markers if m in text]
        start = min(starts)
        end = text.index("{% set href = config.theme.favicon", start)
        return text[:start] + text[end:]

    def test_overrides_base_html_aligned_with_installed_ui(self):
        """overrides/base.html is a full copy of the theme template - after any
        `pip install -U` (requirements are unpinned) it must be re-diffed.
        Allowed difference: only the override region (page-aware hreflang
        alternates + same-language prev/next guard)."""
        import glob
        ov_path = os.path.join(ROOT, "overrides", "base.html")
        self.assertTrue(os.path.exists(ov_path),
                        "overrides/base.html missing - language-switch regression")
        with open(ov_path, encoding="utf-8") as fh:
            override = fh.read()
        pats = glob.glob(os.path.join(
            ROOT, ".venv/lib/python*/site-packages/zensical_ui/templates/base.html"))
        self.assertTrue(pats, "zensical_ui base.html not found in .venv")
        with open(pats[0], encoding="utf-8") as fh:
            stock = fh.read()
        self.assertEqual(
            self._strip_override_regions(override),
            self._strip_override_regions(stock),
            "overrides/base.html is out of sync with the installed zensical_ui "
            "base.html - re-diff and re-apply only the page-aware alternate block")

    def test_referenced_local_assets_exist(self):
        """Every local asset URL referenced by the built pages must exist in
        site/ (regression 2026-12-12: zensical 0.1.6 changed theme asset
        hashes while overrides/base.html still hardcoded the 0.1.5 names ->
        CSS/JS 404 on GitHub Pages, unstyled site)."""
        pages = [os.path.join(SITE, "index.html")]
        for lang in LANGS:
            pages.append(os.path.join(SITE, lang, "index.html"))
            faq = os.path.join(SITE, lang, "90-faq", "index.html")
            if os.path.exists(faq):
                pages.append(faq)
        missing = []
        checked = 0
        for page in pages:
            with open(page, encoding="utf-8") as fh:
                html = fh.read()
            for m in re.finditer(r'(?:href|src)="(\./)?(assets/[^"#?]+)"', html):
                rel = m.group(2)
                checked += 1
                if not os.path.isfile(os.path.join(SITE, *rel.split("/"))):
                    missing.append(f"{os.path.relpath(page, SITE)} -> {rel}")
        self.assertGreater(checked, 0, "no asset references found - test is blind")
        self.assertEqual(missing, [],
                         "referenced local assets missing from site/: "
                         + "; ".join(missing[:10]))

    def test_venv_runs_latest_pypi_release(self):
        """requirements.txt is intentionally unpinned + installed with -U;
        verify the venv actually runs the latest PyPI release (skips offline)."""
        import urllib.request
        installed = subprocess.run([ZENSICAL, "--version"],
                                   capture_output=True, text=True).stdout.strip()
        try:
            with urllib.request.urlopen(
                    "https://pypi.org/pypi/zensical/json", timeout=15) as r:
                latest = json.load(r)["info"]["version"]
        except Exception as e:  # offline CI etc.
            self.skipTest(f"PyPI not reachable: {e}")
        self.assertEqual(
            installed, latest,
            f"zensical {installed} installed but PyPI latest is {latest} - "
            "run: .venv/bin/pip install -U -r requirements.txt")


if __name__ == "__main__":
    unittest.main(verbosity=2)
