"""Quantum One-Liner Sprint entry.

Copies the one-line quantum joke from text.txt to the output
directory as entry.txt.
"""

import os
import shutil
import sys


def resolve_output_dir():
    """Resolve the output directory: MAKEFUN_OUTPUT_DIR, /output, or script dir."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(script_dir, "text.txt")
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(src, "rb") as fh:
        data = fh.read()
    text = data.decode("utf-8")
    if not text.strip():
        raise SystemExit("text.txt must not be only whitespace")
    if not (1 <= len(text) <= 280):
        raise SystemExit("entry must be 1 to 280 characters")
    if os.path.abspath(src) == os.path.abspath(dst):
        # The output directory is the script directory itself; the
        # entry is already in place, so there is nothing to copy.
        return 0
    shutil.copyfile(src, dst)
    with open(dst, "rb") as fh:
        copied = fh.read()
    if copied != data:
        raise SystemExit("copied entry.txt does not match text.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
