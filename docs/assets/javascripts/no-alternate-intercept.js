// Loaded via [project.extra].polyfills, i.e. in <head> BEFORE the theme bundle.
//
// The theme's setupAlternate (bundle fn jc) collects <link rel="alternate"
// hreflang> URLs and intercepts clicks on any link under those prefixes. For
// path-based same-site alternates (our /voltfracht-wiki/de/, /en/) its
// per-prefix sitemap.xml lookup 404s, so the lookup misses and EVERY such
// click (nav links into a language tree, the language switcher on pages whose
// alternates are the language roots) falls back to the bare language root
// instead of the linked page.
//
// Fix: hide the hreflang attribute from the bundle before it initializes, so
// no interception happens and the real (page-aware) hrefs are followed.
// Search engines do not execute JS, so the raw HTML keeps the hreflang tags
// and SEO is unaffected.
(function () {
  document
    .querySelectorAll('link[rel="alternate"][hreflang]')
    .forEach(function (l) {
      l.setAttribute('data-hreflang', l.getAttribute('hreflang'));
      l.removeAttribute('hreflang');
    });

  // Instant navigation swaps only the page content, not the header, so the
  // language switcher's server-rendered href goes stale after an in-app
  // navigation. Recompute it at click time (capture phase, before the theme's
  // handlers) from the current URL: keep the page path, swap the language
  // segment. Example: on /voltfracht-wiki/de/faq/ clicking "English" sets the
  // href to /voltfracht-wiki/en/faq/.
  var base = null; // path-only, e.g. "/voltfracht-wiki/"
  function computeBase() {
    var a = document.querySelector('a.md-select__link');
    if (!a) return;
    try {
      // the theme rewrites link href attributes to absolute URLs; normalize
      // to pathname so it can be compared with location.pathname
      var u = new URL(a.getAttribute('href'), location.href);
      // href may be a language root ("/voltfracht-wiki/de/") or page-aware
      // ("/voltfracht-wiki/de/faq/"); in both cases the base is the prefix
      // before the language segment
      var m = u.pathname.match(/^(.*\/)(de|en)(\/|$)/);
      if (m) base = m[1];
    } catch (e) { /* ignore */ }
  }
  document.addEventListener(
    'click',
    function (e) {
      var a = e.target.closest && e.target.closest('a.md-select__link');
      if (!a) return;
      if (!base) computeBase();
      var lang = a.getAttribute('hreflang');
      var rest = '';
      var path = location.pathname;
      if (base && path.indexOf(base) === 0) {
        var m = path.slice(base.length).match(/^(de|en)(\/.*)?$/);
        if (m) rest = m[2] || '';
      }
      a.setAttribute('href', base + lang + '/' + rest.replace(/^\//, ''));
    },
    true
  );
})();
