#!/bin/sh
# markdownlint gate for the wiki docs — written to be used as a commit action:
#
#   ln -sf ../../scripts/lint-markdown.sh .git/hooks/pre-commit
#
# or call it from any CI step / manually:  sh scripts/lint-markdown.sh
#
# Exit code: 1 when markdownlint reports violations (commit is blocked),
#            0 when clean or when node/npx is unavailable (gate skipped with
#            a warning, so machines without Node can still commit).
set -u
ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
cd "$ROOT" || exit 1

if [ -x node_modules/.bin/markdownlint ]; then
  exec node_modules/.bin/markdownlint --config .markdownlint.json docs
fi
if command -v npx >/dev/null 2>&1; then
  exec npx --yes markdownlint-cli --config .markdownlint.json docs
fi
echo "lint-markdown: node/npx not found, gate skipped (run 'npm install' for the local markdownlint)" >&2
exit 0
