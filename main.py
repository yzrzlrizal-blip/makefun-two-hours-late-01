#!/usr/bin/env python3
"""Validate the committed excuse text and copy it byte for byte to output.

The bounty gate accepts UTF-8 text of 1 to 180 characters, and the brief
asks for a text message of at most 25 words sent after waking up two hours
late.  This program checks both limits (counting a spaced dash as a token,
so the count stays safely under the cap), clears whatever the output
directory already holds without removing the directory itself (it may be a
mount point in the grader), and writes the exact committed bytes.
"""

import os
import shutil
from pathlib import Path

MAX_CHARS = 180
MAX_WORDS = 25


def load_entry(source: Path) -> bytes:
    data = source.read_bytes()
    text = data.decode("utf-8")
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry text is empty")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry text must be a single line")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry text is {len(stripped)} chars, over {MAX_CHARS}")
    words = stripped.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry text is {len(words)} words, over {MAX_WORDS}")
    return data


def clear_contents(directory: Path) -> None:
    for child in sorted(directory.iterdir(), key=lambda p: p.name):
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def main() -> None:
    data = load_entry(Path(__file__).resolve().with_name("entry.txt"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    clear_contents(output_dir)
    (output_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
