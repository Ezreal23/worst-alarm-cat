"""World's Worst Alarm Clock: Wake the Cat.

Writes the single caption-free entry image (1024x1024 JPEG, well under
the 1 MiB gate) to /output/entry.png. The gate accepts a whole PNG or
JPEG at that path. Deterministic: the shipped image bytes are copied
verbatim, so every run produces a byte-identical file.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "alarm-cat.jpg")
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")

    with open(source, "rb") as fh:
        data = fh.read()

    # Gate guard: a whole JPEG, at most 1 MiB.
    assert data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9", "not a JPEG"
    assert len(data) <= 1_048_576, "image over the 1 MiB gate"

    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    with open(target, "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
