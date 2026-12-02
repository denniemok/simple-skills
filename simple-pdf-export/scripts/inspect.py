"""Inspect, clean and diff PDFs (pymupdf + Pillow). Run with python -I.

  inspect.py list  <file.pdf>                       images: page, px size, dpi on page, bytes, filter, alpha
  inspect.py clean <in.pdf> <out.pdf>               garbage=4, deflate, clean (lossless)
  inspect.py diff  <ref.pdf> <new.pdf> [png-dir]    per-page mean / max pixel difference at 144 dpi
"""
import os
import sys

import pymupdf
from PIL import Image, ImageChops, ImageStat


def size(path):
    return f"{os.path.getsize(path) / 1e6:.2f} MB"


def list_images(path):
    doc = pymupdf.open(path)
    print(f"{path}: {len(doc)} pages, {size(path)}")
    seen, total = set(), 0
    for pno, page in enumerate(doc, 1):
        for im in page.get_images(full=True):
            xref, smask, w, h, filt = im[0], im[1], im[2], im[3], im[8]
            if xref in seen:
                continue
            seen.add(xref)
            n = len(doc.xref_stream_raw(xref) or b"") + (len(doc.xref_stream_raw(smask) or b"") if smask else 0)
            total += n
            rects = page.get_image_rects(xref)
            dpi = round(w / (rects[0].width / 72)) if rects and rects[0].width else 0
            print(f"  p{pno} xref {xref}: {w}x{h}px, {dpi} dpi, {n / 1e3:.0f} KB, {filt}, alpha={'yes' if smask else 'no'}")
    print(f"  images total {total / 1e6:.2f} MB")


def clean(src, out):
    doc = pymupdf.open(src)
    doc.save(out, garbage=4, deflate=True, clean=True)
    print(f"{src} {size(src)} -> {out} {size(out)}")


def render(page):
    pix = page.get_pixmap(dpi=144)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def diff(ref, new, png_dir=None):
    a, b = pymupdf.open(ref), pymupdf.open(new)
    print(f"pages {len(a)} vs {len(b)}")
    for i in range(min(len(a), len(b))):
        ia, ib = render(a[i]), render(b[i])
        if ia.size != ib.size:
            print(f"  p{i + 1}: page size differs {ia.size} vs {ib.size}")
            continue
        d = ImageChops.difference(ia, ib).convert("L")
        print(f"  p{i + 1}: mean {ImageStat.Stat(d).mean[0]:.2f}, max {d.getextrema()[1]}")
        if png_dir:
            ib.save(os.path.join(png_dir, f"p{i + 1}.png"))


if __name__ == "__main__":
    cmd, rest = (sys.argv[1], sys.argv[2:]) if len(sys.argv) > 1 else ("", [])
    if cmd == "list" and len(rest) == 1:
        list_images(*rest)
    elif cmd == "clean" and len(rest) == 2:
        clean(*rest)
    elif cmd == "diff" and len(rest) in (2, 3):
        diff(*rest)
    else:
        print(__doc__)
        sys.exit(1)
