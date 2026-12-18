#!/usr/bin/env bash
# Builds the CMYK print PDF and the proof images from card.html.
# Chromium lays the card out (it can only write RGB), then to-cmyk.py rewrites
# the colours as CMYK and marks the file PDF/X-4.
set -euo pipefail
cd "$(dirname "$0")"
icc=/usr/share/color/icc/colord/GRACoL_TR006_coated.icc
python3 make-qr.py
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
chromium --headless --no-sandbox --disable-gpu --user-data-dir="$work/profile" \
  --no-pdf-header-footer --print-to-pdf="$work/chrome.pdf" "file://$PWD/card.html"
python3 to-cmyk.py "$work/chrome.pdf" business-card.pdf
# Proofs are rendered through the GRACoL profile so they show the printed colours.
gs -q -dNOPAUSE -dBATCH -sDEVICE=png16m -r600 -dTextAlphaBits=4 -dGraphicsAlphaBits=4 \
  -sDefaultCMYKICC="$icc" -sOutputFile=proofs/page-%d.png business-card.pdf
python3 proof.py
