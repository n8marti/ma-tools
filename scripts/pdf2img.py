#!/usr/bin/env python3

"""Convert PDF pages to PNG files if they don't already exist in target location."""

import subprocess
import sys
from pathlib import Path


def pdf_to_png(pdf, out_dir="images", dpi=300, color_opt="-gray", image_opt="-png"):
    pdf = Path(pdf)
    out_dir = pdf.parent / out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    prefix = out_dir / pdf.stem
    p = subprocess.run(
        ["pdftoppm", color_opt, image_opt, "-r", str(dpi), str(pdf), str(prefix)],
        check=True,
    )
    return p.returncode


def main():
    returncode = 0
    for pdf in sys.argv[1:]:
        returncode += pdf_to_png(pdf)
    return returncode


if __name__ == "__main__":
    sys.exit(main())