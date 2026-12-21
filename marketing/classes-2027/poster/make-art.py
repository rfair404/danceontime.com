"""Writes art.png: the country swing illustration with its paper tone (about
253 out of 255) pushed to pure white, so no faint box prints around it."""
from pathlib import Path
from PIL import Image

here = Path(__file__).parent
im = Image.open(here / "../../../images/illustrations/country-swing.png").convert("RGB")
im = im.point(lambda v: 255 if v >= 244 else round(v * 255 / 244))
im.save(here / "art.png", optimize=True)
print(f"art.png: {im.width} x {im.height} px")
