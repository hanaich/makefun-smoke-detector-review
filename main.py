"""Smoke Detector Restaurant Review — make.fun entry.

Writes one line (<=180 chars): a kitchen smoke detector's scathing
restaurant review of a burnt dinner, to /output/entry.txt.
"""
import os
import sys

LINE = (
    "I screamed, he waved a tea towel at me, and still served the "
    "cremated garlic bread as 'extra crispy' \u2014 darling, I was the "
    "only thing in that kitchen with taste."
)


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is blank")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must be a single line, no control chars")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry length {len(text)} outside 1-180")
    text.encode("utf-8")  # gate requires UTF-8


def output_path() -> str:
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        try:
            os.makedirs("/output", exist_ok=True)
            return "/output/entry.txt"
        except OSError:
            pass
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    with open(path, encoding="utf-8") as fh:
        back = fh.read()
    validate(back)
    if back != LINE:
        raise ValueError("read-back mismatch")
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
