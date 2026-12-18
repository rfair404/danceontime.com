#!/usr/bin/env bash
# Builds the print PDF and the proof images from card.html.
set -euo pipefail
cd "$(dirname "$0")"
python3 make-qr.py
profile="$(mktemp -d)"
chromium --headless --no-sandbox --disable-gpu --user-data-dir="$profile" \
  --no-pdf-header-footer --print-to-pdf=business-card.pdf "file://$PWD/card.html"
rm -rf "$profile"
pdftoppm -r 600 -png business-card.pdf proofs/page
python3 proof.py
