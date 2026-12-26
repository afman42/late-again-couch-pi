import os
from pathlib import Path

EXCUSE = "Sorry I'm late — I got ready so early I sat down to celebrate, and the couch filed for custody."


def write_entry() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
