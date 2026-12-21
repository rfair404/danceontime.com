#!/usr/bin/env bash
# Builds mmcc-one-page.pdf (US Letter, one page) and a proof image.
set -euo pipefail
cd "$(dirname "$0")"
profile="$(mktemp -d)"
chromium --headless --no-sandbox --disable-gpu --user-data-dir="$profile" \
  --no-pdf-header-footer --print-to-pdf=mmcc-one-page.pdf "file://$PWD/one-page.html" 2>/dev/null
rm -rf "$profile"
pdftoppm -r 110 -png -singlefile mmcc-one-page.pdf proof
pages="$(pdfinfo mmcc-one-page.pdf | awk '/^Pages/ {print $2}')"
[ "$pages" = 1 ] || { echo "expected 1 page, got $pages" >&2; exit 1; }
