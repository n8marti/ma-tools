#!/usr/bin/env python3

"""Create/update a hunspell dictionary using all words in finalized files.

The base folder must be called "MA-WEBBS" and be unique within "$HOME".
The finalized files are assumed to be named like *-ISO.txt.
"""

import argparse
import re
import unicodedata
from pathlib import Path

HUNSPELL_DIR = Path.home() / ".config/enchant/hunspell"
WEBBS_DIR = next(Path.home().rglob("**/MA-WEBBS"))  # assume first found dir is correct
RE_WORDS = re.compile(r"[^\W\d_]+")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("ISO", help="language ISO code")
    args = p.parse_args()
    words = set()
    for fp in WEBBS_DIR.rglob(f"*-{args.ISO.lower()}.txt"):
        text = unicodedata.normalize("NFC", fp.read_text(encoding="utf-8"))
        words.update(RE_WORDS.findall(text))

    dic_file = HUNSPELL_DIR / f"{args.ISO.lower()}_WEBBS.dic"
    aff_file = HUNSPELL_DIR / f"{args.ISO.lower()}_WEBBS.aff"
    dic_file.write_text(
        f"{len(words)}\n" + "\n".join(sorted(words, key=str.casefold)) + "\n", encoding="utf-8"
    )
    aff_file.write_text("SET UTF-8\n", encoding="utf-8")
    

if __name__ == "__main__":
    main()