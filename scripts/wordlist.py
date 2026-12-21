#!/usr/bin/env python3
"""Combine all words from the given input files into a normalized wordlist."""

import argparse
import unicodedata
from pathlib import Path


def main():
    p = argparse.ArgumentParser()
    p.add_argument("files", nargs="+", metavar="FILE", type=Path)
    args = p.parse_args()
    outdir = args.files[0].parent
    outfile = outdir / "wordlist.txt"

    raw = set()
    for fp in args.files:
        with fp.open(encoding="utf-8") as f:
            for line in f:
                raw.update(line.split())
    words = {unicodedata.normalize("NFC", w) for w in raw}
    punc = "".join(
        c for c in set().union(*words)
        if unicodedata.category(c).startswith("P") or unicodedata.category(c).startswith("N")
    )
    wordlist = {w.strip(punc) for w in words}
    wordlist.discard("")
    wordlist = list(wordlist)
    wordlist.sort()
    outfile.write_text("\n".join(wordlist))


if __name__ == "__main__":
    main()