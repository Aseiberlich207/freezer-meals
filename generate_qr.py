#!/usr/bin/env python3
"""Generate QR-code PNGs for each freezer meal page.

Each QR points to that meal's live GitHub Pages URL. Re-run this any time
you add a meal (add it to MEALS below) or change the site URL.

    python generate_qr.py
"""

import qrcode
from qrcode.constants import ERROR_CORRECT_M

# Live site root (GitHub Pages). Change here if the repo/owner ever changes.
BASE_URL = "https://aseiberlich207.github.io/freezer-meals/"

# slug -> page path (relative to BASE_URL). Add new meals here.
MEALS = {
    "salmon-stew": "meals/salmon-stew.html",
    "beef-bone-broth": "meals/beef-bone-broth.html",
}

OUT_DIR = "qr"


def make_qr(url: str, out_path: str) -> None:
    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_M,  # ~15% damage tolerance — good for labels
        box_size=12,
        border=3,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#2e2a23", back_color="white")
    img.save(out_path)
    print(f"  {out_path}  ->  {url}")


def main() -> None:
    import os
    os.makedirs(OUT_DIR, exist_ok=True)
    print("Generating QR codes:")
    for slug, path in MEALS.items():
        url = BASE_URL + path
        make_qr(url, os.path.join(OUT_DIR, f"{slug}.png"))
    print("Done.")


if __name__ == "__main__":
    main()
