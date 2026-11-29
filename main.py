#!/usr/bin/env python3
"""Copy the pre-rendered entry image to the grader output directory.

Standard library only. The grader's Python image has no Pillow and no
fonts, so this program does no drawing at all: it just copies the
entry.png rendered at build time (see render.py) to the output folder.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT, exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"),
                    os.path.join(OUT, "entry.png"))


if __name__ == "__main__":
    main()
