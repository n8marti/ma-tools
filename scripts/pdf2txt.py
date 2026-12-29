#!/usr/bin/env python3

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def main():
    for cmd in ("tesseract", "pdftoppm"):
        if not shutil.which(cmd):
            print(f"Error: {cmd} not installed!")
            sys.exit(1)

    parser = argparse.ArgumentParser()
    parser.add_argument("-l", "--lang", help="tesseract model; e.g. eng or script/Latin")
    parser.add_argument("--wordlist", type=Path, help="wordlist file")
    parser.add_argument("--whitelist-characters", help="whitelist characters")
    parser.add_argument("--whitelist", help="file containing whitelisted characters")
    parser.add_argument("-c", "--config", help="pass config options to tesseract")
    parser.add_argument("infile", metavar="FILE", type=Path, help="source PDF for OCR")
    args = parser.parse_args()
    
    # tessdata_dir_apt = "/usr/share/tesseract-ocr/5/tessdata"
    tessdata_dir = Path.home() / ".var/app/io.github.manisandro.gImageReader/config/tessdata"
    out_dir = Path.cwd()

    # Set options.
    in_file = args.infile.resolve()
    in_dir = in_file.parent
    cmd_opts = [
        "-l", args.lang if args.lang else "script/Latin",
        "--tessdata-dir", str(tessdata_dir),
    ]

    if args.whitelist_characters:
        cmd_opts.extend(["-c", f"tessedit_char_whitelist={args.whitelist_characters}"])
    elif args.whitelist and args.whitelist.is_file():
        cmd_opts.extend(
            [
                "-c",
                f"tessedit_char_whitelist={args.whitelist_file.read_text(encoding="utf-8").strip()}"
            ]
        )
    elif (in_dir / "whitelist.txt").is_file():
        chars = (in_dir / "whitelist.txt").read_text(encoding="utf-8").strip()
        cmd_opts.extend(["-c", f"tessedit_char_whitelist={chars}"])

    if args.wordlist and args.wordlist.is_file():
        cmd_opts.extend(["--user-words", str(args.wordlist)])
    elif (in_dir / "wordlist.txt").is_file():
        cmd_opts.extend(["--user-words", f"{in_dir / 'wordlist.txt'}"])

    with tempfile.TemporaryDirectory() as tmpdir:
        os.chdir(tmpdir)
        # Create PNG images of each PDF page.
        p = subprocess.run(["pdftoppm", "-png", "-r", "300", str(in_file), "page"], check=True)
        if p.returncode != 0:
            print(p.stderr)
        for pg in Path.cwd().glob("page-*.png"):
            outfile = out_dir / f"{in_file.stem}-{pg.stem}.ocr" 
            p = subprocess.run(["tesseract", pg, outfile, *cmd_opts], check=True)
            if p.returncode != 0:
                print(p.stderr)


if __name__ == "__main__":
    main()