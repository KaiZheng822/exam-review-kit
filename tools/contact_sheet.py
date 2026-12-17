#!/usr/bin/env python3
"""Render the first pages of one or more PDFs into a single PNG to eyeball layout.

Usage: python tools/contact_sheet.py OUT.png a.pdf [b.pdf ...] [--pages 4] [--dpi 55]
Needs: pip install pymupdf pillow
"""
import argparse
import io
import sys

try:
    import pymupdf
except ImportError:
    try:
        import fitz as pymupdf
    except ImportError:
        sys.exit("pip install pymupdf pillow")
from PIL import Image


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("pdfs", nargs="+")
    ap.add_argument("--pages", type=int, default=4)
    ap.add_argument("--dpi", type=int, default=55)
    a = ap.parse_args()

    rows = []
    for path in a.pdfs:
        with pymupdf.open(path) as doc:
            imgs = [Image.open(io.BytesIO(doc[i].get_pixmap(dpi=a.dpi).tobytes("png")))
                    for i in range(min(a.pages, len(doc)))]
        rows.append(imgs)
    w = max(sum(i.width for i in r) + 8 * (len(r) + 1) for r in rows)
    h = sum(max(i.height for i in r) + 8 for r in rows) + 8
    sheet = Image.new("RGB", (w, h), (150, 150, 150))
    y = 8
    for r in rows:
        x = 8
        for im in r:
            sheet.paste(im, (x, y))
            x += im.width + 8
        y += max(i.height for i in r) + 8
    sheet.save(a.out)
    print(a.out)


if __name__ == "__main__":
    main()
