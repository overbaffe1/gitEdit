from pathlib import Path
import qrcode
from qrcode.image.svg import SvgPathImage

ASSETS = Path(__file__).resolve().parents[2] / "assets"
TARGET = "https://github.com/overbaffe1/gitEdit"
TITLE = "QR-код: github.com/overbaffe1/gitEdit — отсканируй камерой"


def main():
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=3, box_size=8)
    qr.add_data(TARGET)
    qr.make(fit=True)
    img = qr.make_image(image_factory=SvgPathImage)
    svg = img.to_string()
    if isinstance(svg, bytes):
        svg = svg.decode()
    svg = svg.replace(
        'xmlns="http://www.w3.org/2000/svg">',
        f'xmlns="http://www.w3.org/2000/svg"><title>{TITLE}</title>',
        1,
    )
    svg = svg.replace(
        "<path d=",
        '<rect width="100%" height="100%" fill="#FFF1D9"/><path fill="#292948" d=',
        1,
    )
    svg = svg.replace(' fill="#000000"', "", 1)
    out = ASSETS / "qr-gitedit.svg"
    out.write_text(svg, encoding="utf-8")
    print(f"written {out} {out.stat().st_size}")


if __name__ == "__main__":
    main()
