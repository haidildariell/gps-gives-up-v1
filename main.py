"""Where the GPS Finally Gives Up.

Writes one line of text to entry.txt in the output directory.
Standard library only.
"""

import os
from pathlib import Path

PARTS = [
    "I have driven you to three dead ends,",
    " a lake, and your ex's street.",
    " I am done. Walk.",
]


def build_line():
    """Join the message parts into the single output line."""
    return "".join(PARTS)


def resolve_output_dir():
    """Return the output directory from OUTPUT_DIR (default /output)."""
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def write_line(directory, text):
    """Write text to entry.txt inside directory, creating it best-effort."""
    target = directory / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    return target


def main():
    line = build_line()
    write_line(resolve_output_dir(), line)


if __name__ == "__main__":
    main()
