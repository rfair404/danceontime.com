"""Turns the 150 dpi page renders into proofs: for each size, one image at
trim size and one of the full bleed page with the trim line (blue) and safe
area (dashed pink)."""
from pathlib import Path
from PIL import Image, ImageDraw

DPI = 150
BLEED = round(0.125 * DPI)
SAFE = BLEED + round(0.25 * DPI)
here = Path(__file__).parent / "proofs"

for size in ("tabloid", "letter"):
    src = here / f"{size}-1.png"
    page = Image.open(src).convert("RGB")
    w, h = page.size
    guide = page.copy()
    d = ImageDraw.Draw(guide)
    d.rectangle([BLEED, BLEED, w - BLEED, h - BLEED], outline=(0, 170, 255), width=3)
    for x in range(SAFE, w - SAFE, 24):
        d.line([x, SAFE, x + 12, SAFE], fill=(255, 0, 200), width=3)
        d.line([x, h - SAFE, x + 12, h - SAFE], fill=(255, 0, 200), width=3)
    for y in range(SAFE, h - SAFE, 24):
        d.line([SAFE, y, SAFE, y + 12], fill=(255, 0, 200), width=3)
        d.line([w - SAFE, y, w - SAFE, y + 12], fill=(255, 0, 200), width=3)
    guide.save(here / f"{size}-guides.png")
    page.crop((BLEED, BLEED, w - BLEED, h - BLEED)).save(here / f"{size}.png")
    src.unlink()
