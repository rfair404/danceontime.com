# Business card

Two-sided card for Russell Fair. Trim size 3.5in x 2in, with 0.125in bleed on every side.

| File | What it is |
| --- | --- |
| `card.html` | Source. Page 1 is the front, page 2 the back. |
| `business-card.pdf` | Print file, CMYK, 3.75in x 2.25in pages (trim plus bleed), fonts embedded. |
| `to-cmyk.py` | Rewrites Chromium's RGB PDF as CMYK. Holds the CMYK value for each brand colour. |
| `qr.svg` | QR code for https://www.danceontime.com/biz-card-offer/, written by `make-qr.py`. |
| `proofs/proof-sheet.png` | Both sides at trim size. |
| `proofs/front-guides.png`, `proofs/back-guides.png` | Full bleed pages with the trim line (blue) and safe area (dashed pink). |

Rebuild after editing `card.html`:

```bash
./build.sh
```

Needs `chromium`, `gs` (Ghostscript), Python with Pillow and `qrcode`, and the GRACoL profile from the `colord` package (`/usr/share/color/icc/colord/GRACoL_TR006_coated.icc`).

## Colour

Chromium lays the card out but can only write RGB, so `build.sh` passes its PDF through `to-cmyk.py`. Every colour becomes a fixed DeviceCMYK value; nothing is converted automatically, and a colour missing from the table stops the build.

| Colour | sRGB | C / M / Y / K |
| --- | --- | --- |
| Navy (text, back flood) | `#2f2f41` | 60 / 45 / 0 / 85 |
| Red | `#e5261f` | 0 / 97 / 100 / 0 |
| Coral | `#f88379` | 0 / 62 / 46 / 0 |
| Grey text | `#5c5a5a` | 0 / 0 / 0 / 79 |
| QR code | `#000000` | 0 / 0 / 0 / 100 |
| White | `#ffffff` | no ink |

The most ink anywhere is 197% (red). The file is marked PDF/X-4 with a GRACoL 2006 Coated 1 output intent, and has trim and bleed boxes. It has not been run through a preflight tool; if a printer rejects the PDF/X-4 claim, it is still a plain CMYK PDF.

The proofs are rendered through the same profile, so they show roughly what the press will print.

## Before sending to a printer

- Ask for a printed proof if the red has to match exactly.
- Scan the QR code on a printed copy.
