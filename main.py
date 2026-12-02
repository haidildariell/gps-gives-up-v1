"""GPS Gives Up entry: write the winning one-liner to /output/entry.txt.

Reads the output directory from the OUTPUT_DIR environment variable
(default '/output'), creates it if needed, and writes the entry text.
Standard library only; no network, no subprocess, no runtime introspection.
"""

import os

ENTRY_TEXT = (
    "I have driven you to three dead ends, a lake, and your ex's street. "
    "I am done. Walk."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        pass
    path = os.path.join(output_dir, "entry.txt")
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY_TEXT)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
