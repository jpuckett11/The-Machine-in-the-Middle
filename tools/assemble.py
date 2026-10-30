#!/usr/bin/env python3

import os
import re
import sys

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CHAPTERS = [
    "00_FRONT_AND_ACQUISITION.md",
    "01_ANALYSIS_METHOD.md",
    "02_TRUST_AND_IDENTITY.md",
    "03_CONTROL_AND_COLLECTION.md",
    "04_DELIVERY_SUPPLY_AND_PROOF.md",
    "05_DISCLOSURE_AND_CLOSE.md",
    "06_APPENDICES.md",
]

EMBARGO_LINE = re.compile(r"^>\s*\**EMBARGOED\.", re.I)

WRAPPER_H1 = re.compile(r"^#\s+Chapters\s|^#\s+Chapter\s.*,\s*and\s+Chapter\s")


def strip_leading(text, predicate):
    lines = text.splitlines()
    i = 0
    while i < len(lines) and (not lines[i].strip() or predicate(lines[i])):
        i += 1
    return "\n".join(lines[i:])


def front_matter(text):
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.strip() == "---":
            text = "\n".join(lines[i + 1:])
            break
    return strip_leading(text, lambda l: l.startswith(">") or l.strip() == "---")


def chapter(text):
    text = strip_leading(text, lambda l: WRAPPER_H1.match(l)
                         or EMBARGO_LINE.match(l) or l.strip() in ("---", ">"))
    return "\n".join(l for l in text.splitlines() if not EMBARGO_LINE.match(l))


out = []
for n, name in enumerate(CHAPTERS):
    with open(os.path.join(SRC, name), encoding="utf-8") as fh:
        body = fh.read()

    if n == 0:
        body = front_matter(body)
    else:
        body = chapter(body)
        out.append("\n\n\\newpage\n\n")

    out.append(body.rstrip() + "\n")

sys.stdout.write("".join(out))
