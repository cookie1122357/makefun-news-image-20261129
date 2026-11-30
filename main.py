#!/usr/bin/env python3
"""Entry for make.fun: "Sum up 29 November's world news in one image".

Writes the bundled image to /output/entry.png. Deterministic: a byte-for-byte
copy of the image shipped in this repository. No network access, no
randomness, no timestamps -- every run writes identical bytes.
"""

import hashlib
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    if _sha256(SRC) != _sha256(DST):
        raise SystemExit("copy verification failed: %s != %s" % (SRC, DST))


if __name__ == "__main__":
    main()
