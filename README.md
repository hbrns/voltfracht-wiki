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
pip install -r requirements.txt
zensical build --clean       # render docs/ to site/ using zensical.toml
zensical serve               # serve site/ at http://127.0.0.1:8000
```

Without activation, call the venv binaries directly, e.g.
`.venv/bin/zensical build --clean` on Linux/macOS or
`.venv\Scripts\zensical.exe build --clean` on Windows.

The site configuration lives in `zensical.toml`; content is in `docs/`
(German under `docs/de/`, English under `docs/en/`). The `site/` output
directory is generated and not committed. GitHub Pages deployment is
handled by the workflow in `.github/workflows/docs.yml`.
