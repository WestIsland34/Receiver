"""Crop the NRX01 photos (Receiver/写真) to the board and save them for the docs.

  py tools/crop_nrx01_photos.py [PILLOW_DIR]

  写真/NRX01 TOP.jpg    -> docs/images/nrx01_top.jpg
  写真/NRX01 BOTTOM.jpg -> docs/images/nrx01_bottom.jpg
Boxes (left, top, right, bottom) are in the upright photo (EXIF rotation applied, 2252 x 4000 px) and sit a few
px outside the board edge. They were measured from the pixel colours (the bottom photo's lower and left edges
are dark, so they are set by hand).
"""
import os, sys
if len(sys.argv) > 1:
    sys.path.insert(0, sys.argv[1])
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SRC = os.path.join(os.path.dirname(REPO), "写真")
OUT = os.path.join(REPO, "docs", "images")
W = 1000                                    # output width in px
JOBS = [("NRX01 TOP.jpg", "nrx01_top.jpg", (546, 862, 1670, 2446)),
        ("NRX01 BOTTOM.jpg", "nrx01_bottom.jpg", (492, 1044, 1786, 2814))]

for src, dst, box in JOBS:
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, src))).convert("RGB")
    c = im.crop(box)
    c = c.resize((W, round(c.height * W / c.width)), Image.LANCZOS)
    c.save(os.path.join(OUT, dst), quality=88, optimize=True, progressive=True)
    print("%s box %s -> %s %dx%d" % (src, box, dst, c.width, c.height))
