#!/usr/bin/env python3
"""Write the wallet's one-line Yelp review to /output/entry.txt.

Gate (from the kit RULES): /output/entry.txt must be UTF-8 text of
1 to 199 characters, not only white space. This entry is a single
line with no trailing newline.
"""

import os
import shutil
import sys
import tempfile

ENTRY = (
    "★★☆☆☆ Five years as his wallet: $9 delivery fee on $11 fries, "
    "$15 gym app unused since January, $97 1am air fryer, "
    "$410 'investment' coin now worth $6 — I'd leave, "
    "but he pats me like a loyal dog."
)
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Enforce the published gate before touching /output."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1 to 199 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text.encode("utf-8")


def clear_contents(directory):
    """Remove only the contents of directory, never following symlinks."""
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.islink(path) or not os.path.isdir(path):
            os.unlink(path)
        else:
            shutil.rmtree(path)


def main():
    payload = validate(ENTRY)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    if os.path.islink(OUTPUT_DIR) or not os.path.isdir(OUTPUT_DIR):
        raise RuntimeError("/output is not a real directory")
    clear_contents(OUTPUT_DIR)

    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        # mkstemp creates mode 0600; the grader may read as another user.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_FILE)
        dir_fd = os.open(OUTPUT_DIR, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

    with open(OUTPUT_FILE, "rb") as handle:
        readback = handle.read()
    if readback != payload:
        raise RuntimeError("readback does not match the entry")
    # The readback must also decode as UTF-8 and satisfy the gate.
    validate(readback.decode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
