"""Held High, Leaning Low.

A tiny flour-dusted kitchen robot holds a hilariously lopsided,
drooping sourdough loaf high overhead on one tiptoe foot, leaning
like a counterweight, beaming with oblivious pride.
"""

import os


def main():
    # The artwork ships beside this program; stream it byte-for-byte
    # into the grader's output directory as entry.png (1024x1024 PNG).
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "art.png"), "rb") as src:
        data = src.read()
    out = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.png")
    with open(out, "wb") as dst:
        dst.write(data)


if __name__ == "__main__":
    main()
