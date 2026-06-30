# From the Freezer

Scannable QR labels for home-cooked freezer meals. Each QR code on a container
opens a simple mobile page with the meal's **name, ingredients, nutrition, and
reheat instructions** — so anyone can scan and know exactly what they're warming up.

Hosted free on **GitHub Pages**. Public on purpose (so a phone can scan with no
login) — contains only meal info, no personal data.

## Live site

- Home: https://aseiberlich207.github.io/freezer-meals/
- Salmon Stew: https://aseiberlich207.github.io/freezer-meals/meals/salmon-stew.html
- Beef Bone Broth: https://aseiberlich207.github.io/freezer-meals/meals/beef-bone-broth.html

## Layout

```
index.html              landing page (lists all meals)
meals/*.html            one page per meal
assets/style.css        shared styling
qr/*.png                generated QR codes (one per meal)
generate_qr.py          regenerates the QR codes
```

## Add a new meal

1. Copy an existing file in `meals/` and edit the name, ingredients, nutrition, reheat note.
2. Add a link to it in `index.html`.
3. Add its slug + path to the `MEALS` dict in `generate_qr.py`.
4. Run `python generate_qr.py` to make its QR code.
5. Commit and push. GitHub Pages updates in ~1 minute.

## Regenerate QR codes

```
python generate_qr.py
```

PNGs land in `qr/`. Print them on labels with the meal name and a blank
"Frozen on: ____" line, and stick one on each container.
