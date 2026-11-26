"""The Robot Vacuum's Funniest Excuse.

One line, at most 120 characters, in which a robot vacuum explains why
it missed a spot. The program writes the line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = "My brushes spun, my suction screamed, and the spot just sat there. I respect it now. We are roommates."


def validate(text):
    """Mirror the bounty gate: UTF-8 text of 1 to 120 characters,
    not only white space, a single line."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")
    if not (1 <= len(text) <= 120):
        raise ValueError("entry must be 1 to 120 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read it back and prove the file on disk is exactly the line:
    # a silent short write would otherwise pass unnoticed.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != LINE:
        raise ValueError("read-back mismatch: file does not match the line")
    print("wrote %s (%d chars, read-back verified)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
