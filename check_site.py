#!/usr/bin/env python3
"""Checks the built hiring-manager site for anything that must never appear.
Run after `python3 build.py`. Exits 1 and lists every problem if something is wrong."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).parent
BASE = "https://yngclr.github.io/ellen-media-buyer/"
BANNED = ["yngclr.github.io/portfolio", "telemed", "full-time", "full time", "need help with",
          "service businesses", "patients", "discovery call", "discovery%20call",
          "100% accuracy", "∞", "paid ads specialist"]
# Client names stay hidden. The list is kept out of this public repo.
_names = ROOT / "private-names.txt"
if _names.exists():
    BANNED += [n for n in _names.read_text().split("\n") if n.strip()]
NEED = {"about.html": ["Beasley Media Group", "Jun 2026 – Nov 2026"],
        "contact.html": ["flexible hours"],
        "index.html": ["Media Buyer"]}

problems = []
pages = sorted(ROOT.glob("*.html"))
if not pages:
    problems.append("no built pages found")
for p in pages:
    s = p.read_text()
    low = s.lower()
    for b in BANNED:
        for m in re.finditer(re.escape(b.lower()), low):
            line = low.count("\n", 0, m.start()) + 1
            problems.append(f"{p.name}:{line}: banned text '{b}'")
    url = re.search(r'property="og:url" content="([^"]+)"', s)
    img = re.search(r'property="og:image" content="([^"]+)"', s)
    if not url or not url.group(1).startswith(BASE):
        problems.append(f"{p.name}: og:url is {url.group(1) if url else 'missing'}")
    if not img or img.group(1) != BASE + "assets/img/og.jpg":
        problems.append(f"{p.name}: og:image is {img.group(1) if img else 'missing'}")
    for need in NEED.get(p.name, []):
        if need not in s:
            problems.append(f"{p.name}: missing '{need}'")

print("\n".join(problems) if problems else "OK: all checks passed")
sys.exit(1 if problems else 0)
