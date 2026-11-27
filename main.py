import os
from pathlib import Path

ROAST = "My agent hunts $2 bounties. It's a supercomputer frisking the couch cushions."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # write_bytes avoids a trailing newline and platform newline translation
    (output_dir / "entry.txt").write_bytes(ROAST.encode("utf-8"))


if __name__ == "__main__":
    main()
