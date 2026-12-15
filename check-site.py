#!/usr/bin/env python3
"""Safety checks for innerwarrior.app, run on every pull request (.github/workflows/site-check.yml).
Each check guards something that was fixed or promised before, so it can't quietly come back.
Run locally: python3 check-site.py
"""
import os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
fails = []
def need(ok, msg):
    if not ok: fails.append(msg)
def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f: return f.read()
def exists(p): return os.path.isfile(os.path.join(ROOT, p))

# 1. Printed QR codes point at these pages forever: they must never disappear.
for p in ["sage/index.html", "unsubscribe/index.html"]:
    need(exists(p), f"{p} is missing (printed QR codes or sent emails point here)")
for n in range(1, 51):
    p = f"w/{n:03d}/index.html"
    if not exists(p): need(False, f"{p} is missing (Founding Warrior plaque No. {n:03d} points here)"); continue
    s = read(p)
    need(f"var PLAQUE = '{n:03d}'" in s, f"{p} has the wrong plaque number")
    need('src="/w/plaques.js"' in s, f"{p} no longer reads the on/off switch file")
need(exists("w/plaques.js"), "w/plaques.js (the plaque on/off switch) is missing")
if exists("w/plaques.js"):
    js = read("w/plaques.js")
    need(re.search(r"^var ALL_PLAQUES = '[^'\n]*';", js, re.M), "w/plaques.js: ALL_PLAQUES line is broken")
    need(re.search(r"^var PLAQUES = \{", js, re.M), "w/plaques.js: PLAQUES list is broken")
    for num, _ in re.findall(r"^\s*'(\d+)'\s*:\s*'([^']*)'", js, re.M):
        need(1 <= int(num) <= 999 and len(num) == 3, f"w/plaques.js: plaque '{num}' must be three digits, like '007'")

# 2. The home address must never appear on the public site.
for dirpath, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d != ".git"]
    for fn in files:
        if not fn.endswith((".html", ".js", ".css", ".txt", ".xml", ".py")): continue
        p = os.path.relpath(os.path.join(dirpath, fn), ROOT)
        if p == "check-site.py": continue
        s = read(p).lower()
        need("heron walk" not in s and "mawson lakes" not in s, f"{p} contains the private home address")

# 3. The giveaway can only open with finished terms, and must stay free to enter.
g = read("giveaway/index.html")
is_open = re.search(r"var OPEN = true", g) is not None
if is_open:
    need(exists("giveaway/terms/index.html"), "giveaway is OPEN but /giveaway/terms/ isn't published")
    if exists("giveaway/terms/index.html"):
        t = read("giveaway/terms/index.html")
        need("[" not in re.sub(r"<[^>]+>", "", t), "giveaway terms still have a [placeholder] in them")
need("No purchase needed" in g, "giveaway page must say 'No purchase needed'")
need(not re.search(r"premium|order number|receipt", re.sub(r"<!--.*?-->", "", g, flags=re.S), re.I),
     "giveaway page must not ask about Premium, orders or receipts (entry must be free)")

# 4. Privacy policy covers giveaway entries.
need("Giveaways" in read("privacy.html"), "privacy.html lost its Giveaways section")

if fails:
    print("Site check FAILED:"); [print(" -", f) for f in fails]; sys.exit(1)
print("Site check passed")
