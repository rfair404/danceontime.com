"""Turns the 600 dpi page renders into proofs: one per side with trim and
safe-area guides, and one sheet showing both sides at trim size."""
from pathlib import Path
from PIL import Image, ImageDraw

DPI = 600
BLEED = int(0.125 * DPI)
SAFE = int(0.25 * DPI)
here = Path(__file__).parent / "proofs"
sides = {"front": here / "page-1.png", "back": here / "page-2.png"}
trimmed = []

for name, src in sides.items():
    page = Image.open(src).convert("RGB")
    w, h = page.size
    guide = page.copy()
    d = ImageDraw.Draw(guide)
    d.rectangle([BLEED, BLEED, w - BLEED, h - BLEED], outline=(0, 170, 255), width=4)
    for x in range(SAFE, w - SAFE, 40):
        d.line([x, SAFE, x + 20, SAFE], fill=(255, 0, 200), width=3)
        d.line([x, h - SAFE, x + 20, h - SAFE], fill=(255, 0, 200), width=3)
    for y in range(SAFE, h - SAFE, 40):
        d.line([SAFE, y, SAFE, y + 20], fill=(255, 0, 200), width=3)
        d.line([w - SAFE, y, w - SAFE, y + 20], fill=(255, 0, 200), width=3)
    guide.save(here / f"{name}-guides.png")
    trimmed.append(page.crop((BLEED, BLEED, w - BLEED, h - BLEED)))
    src.unlink()

tw, th = trimmed[0].size
pad = 150
sheet = Image.new("RGB", (tw + 2 * pad, 2 * th + 3 * pad), (226, 222, 222))
for i, card in enumerate(trimmed):
    x, y = pad, pad + i * (th + pad)
    ImageDraw.Draw(sheet).rectangle([x + 10, y + 14, x + tw + 10, y + th + 14], fill=(196, 190, 190))
    sheet.paste(card, (x, y))
sheet.save(here / "proof-sheet.png")
