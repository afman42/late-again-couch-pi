import os
from pathlib import Path

ENTRY = "Sorry I'm late — I got ready so early I sat down to celebrate, and the couch filed for custody."


if __name__ == "__main__":
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
