#!/usr/bin/env python3
"""Copy entry.png to /output/entry.png. Standard library only, no network."""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT, exist_ok=True)
dst = os.path.join(OUT, "entry.png")
shutil.copyfile(SRC, dst)
print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))
