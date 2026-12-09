"""Write the traffic-light and missed-bus one-liner as the bounty entry."""

import os
from pathlib import Path
import tempfile


ENTRY = "I clicked every traffic light and still missed my bus."


def output_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None:
        directory = Path(configured)
        directory.mkdir(parents=True, exist_ok=True)
        return directory

    for directory in (Path("/output"), Path("./out")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryFile(dir=directory):
                pass
            return directory
        except OSError:
            continue

    return Path(tempfile.mkdtemp(prefix="makefun-robot-proof-"))


def main() -> None:
    if not ENTRY.strip() or len(ENTRY) > 250 or len(ENTRY.splitlines()) != 1:
        raise ValueError("The entry must be non-blank, single-line, and at most 250 characters.")
    destination = output_directory() / "entry.txt"
    destination.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
