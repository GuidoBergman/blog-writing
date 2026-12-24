#!/usr/bin/env python3
"""Check that every quote in GUIDELINES.md appears in its source file.

A quote is a blockquote whose last line names the source slug in backticks:

    > "Text copied from the article."
    > — `pg-writing-briefly`

The quoted text must sit between the first and last double quote of the
blockquote. An ellipsis (... or …) splits it into pieces that must all appear,
in order. Matching ignores whitespace, curly-vs-straight quotes and Markdown
emphasis and links, so a quote copied from a hard-wrapped or styled source
still matches. Exits 1 if any quote is not found.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDE = ROOT / "GUIDELINES.md"
SOURCES = ROOT / "sources"


def norm(text):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # [x](url) -> x
    text = text.replace("\\", "")
    for a, b in (("“", '"'), ("”", '"'), ("‘", "'"), ("’", "'"), ("—", "-"), ("–", "-"), ("→", "->")):
        text = text.replace(a, b)
    text = re.sub(r"[*_`]", "", text)
    return re.sub(r"\s+", " ", text).strip().lower()


def quotes(guide):
    blocks, cur = [], []
    for line in guide.splitlines() + [""]:
        if line.startswith(">"):
            cur.append(line.lstrip(">").strip())
        elif cur:
            blocks.append(cur)
            cur = []
    for block in blocks:
        m = re.search(r"`([a-z0-9-]+)`\s*$", block[-1])
        if not m:
            continue
        body = " ".join(block[:-1])
        first, last = body.find('"'), body.rfind('"')
        if first == -1 or last <= first:
            first, last = body.find("“"), body.rfind("”")
        yield m.group(1), body[first + 1 : last]


def main():
    bad = ok = 0
    cache = {}
    for slug, quote in quotes(GUIDE.read_text(encoding="utf-8")):
        path = SOURCES / f"{slug}.md"
        if not path.exists():
            print(f"NO SOURCE  {slug}: {quote[:70]}")
            bad += 1
            continue
        src = cache.setdefault(slug, norm(path.read_text(encoding="utf-8")))
        pos, found = 0, True
        for piece in re.split(r"\.\.\.|…", quote):
            piece = norm(piece)
            if not piece:
                continue
            i = src.find(piece, pos)
            if i == -1:
                found = False
                break
            pos = i + len(piece)
        if found:
            ok += 1
        else:
            bad += 1
            print(f"NOT FOUND  {slug}: {quote[:90]}")
    print(f"{ok} quotes found, {bad} failed")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
