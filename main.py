"""Cat's Out-of-Office entry.

Writes one auto-reply line to entry.txt in the output directory.
The output directory comes from MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
from pathlib import Path

REPLY = (
    "Auto-reply: my human is on vacation and left me in charge, "
    "so your email was reviewed, sat on, and rejected — please resubmit with tuna."
)


def output_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    output_path().write_text(REPLY, encoding="utf-8")


if __name__ == "__main__":
    main()
