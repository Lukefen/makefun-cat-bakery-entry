"""Entry for 'A Cat Secretly Running a Christmas Bakery: Picture Contest'.

Copies the bundled picture to the contest output path. The picture is a
1024x1024 JPEG well under the 1 MiB cap; the sandbox expects the bytes at
/output/entry.png (JPEG content is accepted there).
"""

import shutil
from pathlib import Path

MAX_BYTES = 1024 * 1024  # contest cap: 1 MiB


def main() -> None:
    src = Path(__file__).with_name("entry.jpg")
    data = src.read_bytes()
    if not data:
        raise ValueError("entry.jpg is empty")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.jpg is {len(data)} bytes, over the 1 MiB cap")
    if not data.startswith(b"\xff\xd8\xff"):
        raise ValueError("entry.jpg does not start with the JPEG signature")
    for out in (Path("output/entry.png"), Path("/output/entry.png")):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, out)
        except OSError:
            pass


if __name__ == "__main__":
    main()
