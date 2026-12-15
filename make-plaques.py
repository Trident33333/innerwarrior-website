#!/usr/bin/env python3
"""Makes the Founding Warrior plaque pages: innerwarrior.app/w/001 to /w/050.

Each plaque carries a QR code with its own permanent address. Until a plaque is switched on, its page shows a
quiet "waiting to be awakened" Sage page. Switch plaques on in w/plaques.js (no rebuild needed).

Run once:  python3 make-plaques.py .           (writes w/NNN/index.html)
QR images: python3 make-plaques.py . --qr DIR   (also writes NNN.png and NNN.svg into DIR; needs `pip install segno`)

Never delete or rename a /w/NNN page: printed plaques point there forever.
To add more plaques later, raise COUNT and run it again (existing pages are rewritten identically).
"""
import os, sys

COUNT = 50
DOMAIN = "https://innerwarrior.app"

def url(n): return f"{DOMAIN}/w/{n:03d}"

PAGE = """<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Founding Warrior No. {num} | Inner Warrior</title>
<!--
  Permanent address printed as the QR code on Founding Warrior plaque No. {num}.
  Never delete or rename this page: the printed plaque points here forever.
  To switch this plaque on, add it to /w/plaques.js. Nothing in this file needs to change.
-->
<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png">
<link href="https://fonts.googleapis.com/css2?family=Marcellus&family=Manrope:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/w/plaque.css">
<script>var PLAQUE = '{num}';</script>
<script src="/w/plaques.js"></script>
<script>
  (function () {{
    var go = (typeof PLAQUES === 'object' && PLAQUES[PLAQUE]) || (typeof ALL_PLAQUES === 'string' && ALL_PLAQUES);
    if (go) location.replace(go);
  }})();
</script>
</head>
<body>
<div class="card">
  <img src="/img/sage-float.jpg" width="240" height="240" alt="The Sage floating cross-legged in meditation">
  <p class="no">Founding Warrior No. {num}</p>
  <h1>This plaque is waiting to be awakened.</h1>
  <p>Thank you for being one of the first. Something special will open here soon, so keep your plaque close and scan it again later.</p>
  <p><a class="btn" href="/">Visit Inner Warrior</a></p>
</div>
</body>
</html>
"""

def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for n in range(1, COUNT + 1):
        d = os.path.join(out, "w", f"{n:03d}")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w") as f:
            f.write(PAGE.format(num=f"{n:03d}"))
    if "--qr" in sys.argv:
        import segno
        qdir = sys.argv[sys.argv.index("--qr") + 1]
        os.makedirs(qdir, exist_ok=True)
        for n in range(1, COUNT + 1):
            q = segno.make_qr(url(n), error="q")
            q.save(os.path.join(qdir, f"plaque-{n:03d}.png"), scale=40, border=4)
            q.save(os.path.join(qdir, f"plaque-{n:03d}.svg"), scale=10, border=4, xmldecl=False)
    print(f"wrote {COUNT} plaque pages")

if __name__ == "__main__":
    main()
