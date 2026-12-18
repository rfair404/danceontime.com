"""Writes qr.svg, the QR code on the back of the card."""
from pathlib import Path
import qrcode
import qrcode.image.svg

URL = "https://www.danceontime.com/biz-card-offer/"

q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0, box_size=10)
q.add_data(URL)
q.make(fit=True)
q.make_image(image_factory=qrcode.image.svg.SvgPathImage).save(Path(__file__).parent / "qr.svg")
print(f"qr.svg: {URL} ({q.modules_count} x {q.modules_count} modules)")
