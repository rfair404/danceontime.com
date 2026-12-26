#!/usr/bin/env bash
# Builds the print PDFs and the proof images from poster.html.
# poster.html is the tabloid size; the letter size is the same file with the
# three lines marked SIZE rewritten.
set -euo pipefail
cd "$(dirname "$0")"
python3 make-qr.py
python3 make-art.py

render() { # name, html file
  local profile; profile="$(mktemp -d)"
  chromium --headless --no-sandbox --disable-gpu --user-data-dir="$profile" \
    --no-pdf-header-footer --print-to-pdf="thursday-classes-$1.pdf" "file://$PWD/$2" 2>/dev/null
  rm -rf "$profile"
  pdftoppm -r 150 -png "thursday-classes-$1.pdf" "proofs/$1"
}

render tabloid poster.html

sed -e 's|size: 11.25in 17.25in;|size: 8.75in 11.25in;|' \
    -e 's|--u: 0.11in; |--u: 0.085in;|' \
    -e 's|--h: 17in; |--h: 11in; |' poster.html > .poster-letter.html
grep -q 'size: 8.75in 11.25in' .poster-letter.html && grep -q -- '--u: 0.085in' .poster-letter.html \
  && grep -q -- '--h: 11in' .poster-letter.html || { echo "letter size rewrite failed" >&2; exit 1; }
render letter .poster-letter.html
rm .poster-letter.html

python3 proof.py
