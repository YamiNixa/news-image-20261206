"""Entry for make.fun news-image-20261206.

Copies the pre-built front-page image (art.jpg) to the grader's output
directory as entry.png. Deterministic: the output is a byte-for-byte copy
of the bundled image, so repeated runs produce identical files.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "art.jpg"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(SOURCE, destination)
    # Fail loudly on a partial write instead of handing the grader a
    # truncated image: the copy must be exactly the bundled file.
    if destination.stat().st_size != SOURCE.stat().st_size:
        raise RuntimeError("entry.png size does not match art.jpg")


if __name__ == "__main__":
    main()
