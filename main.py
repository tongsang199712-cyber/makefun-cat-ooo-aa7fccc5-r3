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


CHAR_LIMIT = 200


def check_reply(text: str) -> str:
    if not text.strip():
        raise SystemExit("auto-reply must not be blank")
    if "\n" in text:
        raise SystemExit("auto-reply must stay on one line")
    if len(text) > CHAR_LIMIT:
        raise SystemExit(f"auto-reply is {len(text)} chars, over the {CHAR_LIMIT} limit")
    return text


def output_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    reply = check_reply(REPLY)
    path = output_path()
    path.write_text(reply, encoding="utf-8")
    if path.read_text(encoding="utf-8") != reply:
        raise SystemExit("written auto-reply does not match the source line")
    print(f"wrote {len(reply)} chars to {path}")


if __name__ == "__main__":
    main()
