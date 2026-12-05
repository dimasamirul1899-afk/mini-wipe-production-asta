"""Write the competition's single-line entry without network access."""

import os
from pathlib import Path


ENTRY = "Wait, the replica deleted it too? I thought it was there to stop me."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
