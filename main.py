#!/usr/bin/env python3
"""Entry point for the news-26-b75-numbers make.fun entry.

The graded program is deliberately tiny: the picture itself is rendered
at build time by gen.py (which uses Pillow) and committed to this repo as
entry.png, while this file -- the only code the grader runs -- uses
nothing but the Python standard library, so it also runs in the
grader's stdlib-only sandbox where Pillow and numpy do not exist.

What it does, in one step: copy the committed entry.png into the
directory the grader names through MAKEFUN_OUTPUT_DIR (default "out"),
so the file the judge sees is byte-for-byte the image this repo holds.
The copy is deterministic: the same input bytes always produce the
same output bytes, and running the program twice writes identical
files, as the competition requires.

Layout of this repository:
    entry.png   the rendered front page (1024x1024, under 1 MiB)
    gen.py      the build-time renderer (Pillow; not run by the grader)
    main.py     this file -- the graded, stdlib-only entry point
    README.md   what the entry is, with live make.fun badges
    LICENSE     MIT licence for the repository

Usage, exactly as the grader runs it:
    MAKEFUN_OUTPUT_DIR=/output python3 main.py

Local check (mirrors the grader: fresh directory, no Pillow):
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
    sha256sum out/entry.png entry.png   # the two hashes must match

Exit codes: 0 when the copy lands and the output is a whole PNG of
at most 1 MiB and 1024x1024; 1 with a message on stderr otherwise.
No network, no environment secrets, no writes outside the output
directory -- the program only reads entry.png next to itself and
writes entry.png into the output directory.
"""

import hashlib
import os
import shutil
import sys

# The image must stay inside the competition's guardrails: at most
# 1024 by 1024 pixels and at most 1 MiB (1048576 bytes). The PNG
# header carries the dimensions in bytes 16..24 (big-endian width
# and height), and the signature is the fixed 8-byte PNG magic.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
MAX_SIDE = 1024


def fail(message):
    """Print an error and exit non-zero, the way the grader expects."""
    print("main.py: " + message, file=sys.stderr)
    return 1


def png_dimensions(data):
    """Return (width, height) from a PNG header, or None if not a PNG."""
    if len(data) < 24 or data[:8] != PNG_MAGIC:
        return None
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def main():
    """Copy entry.png to MAKEFUN_OUTPUT_DIR/entry.png, then verify it.

    The copy is a plain file copy, never a re-encode: re-encoding
    could change bytes between the two grader runs, while copyfile
    keeps the output identical to the committed image every time.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    target = os.path.join(outdir, "entry.png")
    if not os.path.isfile(source):
        return fail("entry.png missing next to main.py")
    os.makedirs(outdir, exist_ok=True)
    shutil.copyfile(source, target)
    with open(target, "rb") as handle:
        data = handle.read()
    size = len(data)
    if size > MAX_BYTES:
        return fail("output is %d bytes, over the 1 MiB cap" % size)
    dims = png_dimensions(data)
    if dims is None:
        return fail("output is not a whole PNG file")
    if dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        return fail("output is %dx%d, over 1024x1024" % dims)
    digest = hashlib.sha256(data).hexdigest()
    print("copied entry.png -> %s (%dx%d, %d bytes, sha256 %s)"
          % (target, dims[0], dims[1], size, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
