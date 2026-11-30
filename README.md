# Voltfracht Wiki

Wiki for the [Voltfracht](https://voltfracht.sgio.app/) game.

## Goals

- Gameplay Guide

## Development

This wiki is built using:

- [Zensical](https://zensical.org/)
- GitHub Pages

### Build and serve locally

Requirements: Python 3.14+.

```sh
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux / macOS
pip install -U -r requirements.txt   # -U: always upgrade to the latest Zensical
zensical build --clean       # render docs/ to site/ using zensical.toml
zensical serve               # serve site/ at http://127.0.0.1:8000
```

`requirements.txt` intentionally leaves `zensical` unpinned and all install
commands use `-U`, so the local venv, the Docker build and CI always run the
latest Zensical release.

Without activation, call the venv binaries directly, e.g.
`.venv/bin/zensical build --clean` on Linux/macOS or
`.venv\Scripts\zensical.exe build --clean` on Windows.

### Tests

Two layers; both build `site/` via `zensical build --clean` first:

- `tests/test_site.py` — static checks on the built HTML (language-switch
  hrefs, sidebar nav, prev/next links, internal links, theme features).
  Stdlib only.
- `tests/test_browser.py` — real-browser regression test (playwright) that
  clicks the header language switcher and asserts the resulting URL keeps
  the page path (regression: switching on a sub-page used to land on the
  language root). `playwright` is in `requirements.txt`; the browser binary
  needs one extra step: `.venv/bin/playwright install chromium`. The test
  fails with install instructions if either is missing.

```sh
.venv/bin/python -m unittest discover -s tests -v
```

The site configuration lives in `zensical.toml`; content is in `docs/`
(German under `docs/de/`, English under `docs/en/`). The `site/` output
directory is generated and not committed. GitHub Pages deployment is
handled by the workflow in `.github/workflows/docs.yml`.
