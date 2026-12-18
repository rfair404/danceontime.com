# Business card

Two-sided card for Russell Fair. Trim size 3.5in x 2in, with 0.125in bleed on every side.

| File | What it is |
| --- | --- |
| `card.html` | Source. Page 1 is the front, page 2 the back. |
| `business-card.pdf` | Print file, 3.75in x 2.25in pages (trim plus bleed), fonts embedded. |
| `qr.svg` | QR code for https://www.danceontime.com/biz-card-offer/, written by `make-qr.py`. |
| `proofs/proof-sheet.png` | Both sides at trim size. |
| `proofs/front-guides.png`, `proofs/back-guides.png` | Full bleed pages with the trim line (blue) and safe area (dashed pink). |

Rebuild after editing `card.html`:

```bash
./build.sh
```

Needs `chromium`, `pdftoppm` and Python with Pillow and `qrcode`.

## Before sending to a printer

- The PDF is RGB. Most online printers convert it; ask for a printed proof if the red (`#e5261f`) has to match.
- Scan the QR code on a printed copy.
