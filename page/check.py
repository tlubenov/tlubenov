#!/usr/bin/env python3
"""Checks the built pages: local files, anchors, both languages alike, nothing private, no outside requests."""
import re
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
ROOT = DOCS.parent
# Words that must never appear in public material, one per line. The list is itself private, so it is kept
# next to this repository and never in it.
WORDS = ROOT.parent / "private-words.txt"
PRIVATE = WORDS.read_text(encoding="utf-8").split("\n") if WORDS.exists() else []
PRIVATE = [w.strip().lower() for w in PRIVATE if w.strip()]
errors = []
pages = {"en": DOCS / "index.html", "bg": DOCS / "bg" / "index.html"}
html = {l: p.read_text(encoding="utf-8") for l, p in pages.items()}

for l, p in pages.items():
    h = html[l]
    for ref in re.findall(r'(?:src|href|srcset)="([^"]+)"', h):
        if ref.startswith("#"):
            if f'id="{ref[1:]}"' not in h:
                errors.append(f"{l}: no element for {ref}")
        elif not ref.startswith("https://"):
            target = (p.parent / ref).resolve()
            if not (target / "index.html" if ref.endswith("/") else target).exists():
                errors.append(f"{l}: missing file {ref}")
    if re.search(r'(?:src|srcset)="https?:', h) or "<script" in h:
        errors.append(f"{l}: loads something from outside, or a script")
    og = re.search(r'og:image" content="[^"]+/(assets/[^"]+)"', h)
    if not og or not (DOCS / og.group(1)).exists():
        errors.append(f"{l}: missing social image")
    if f'<html lang="{l}">' not in h:
        errors.append(f"{l}: wrong lang")

shape = {l: re.findall(r"<(h1|h2|article|section|li|p|img|small)\b", h) for l, h in html.items()}
if shape["en"] != shape["bg"]:
    errors.append("the two languages do not have the same structure")

texts = {**html, "README": (ROOT / "README.md").read_text(encoding="utf-8")}
for name, h in texts.items():
    for word in PRIVATE:
        if re.search(rf"\b{re.escape(word)}\b", h.lower()):
            errors.append(f"{name}: private word {word!r}")
for ref in re.findall(r'(?:src|srcset)="([^"]+)"|\]\((?!https?:|#)([^)]+)\)', texts["README"]):
    ref = ref[0] or ref[1]
    if not ref.startswith("http") and not (ROOT / ref).exists():
        errors.append(f"README: missing file {ref}")

if not PRIVATE:
    print(f"note: {WORDS} not found, private words not checked")
print("\n".join(errors) or "all checks passed")
sys.exit(bool(errors))
