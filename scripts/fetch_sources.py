#!/usr/bin/env python3
"""Fetch every article in sources/SOURCES.tsv into sources/<slug>.md.

Run once. Re-running skips files that already exist unless --force is given.
Extraction is borrowed from the read-web skill's read.py, which is not part of
this repo. Set READ_PY to its path before running.
"""
import argparse
import importlib.util
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "sources"
READ_PY = os.environ.get("READ_PY")
if not READ_PY:
    sys.exit("Set READ_PY to the path of the read-web skill's read.py")

spec = importlib.util.spec_from_file_location("readpy", READ_PY)
readpy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(readpy)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    rows = (SOURCES / "SOURCES.tsv").read_text().splitlines()[1:]
    failed = []
    for row in rows:
        slug, url = row.split("\t")
        out = SOURCES / f"{slug}.md"
        if out.exists() and not args.force:
            print(f"skip  {slug}")
            continue
        try:
            fields, body = readpy.fetch(url)
        except SystemExit as e:
            failed.append(slug)
            print(f"FAIL  {slug} (exit {e.code})", file=sys.stderr)
            continue
        out.write_text(f"{readpy.frontmatter(fields)}\n\n{body.strip()}\n", encoding="utf-8")
        print(f"ok    {slug}  {len(body)} chars")
    if failed:
        print("Failed: " + ", ".join(failed), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
