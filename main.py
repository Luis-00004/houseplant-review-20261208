#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun entry.

Reads entry.txt next to this file, validates it (1-199 chars),
and writes it byte-identically to /output/entry.txt.
Stdlib only. No network, no randomness, no clock, no env reads.
"""

from pathlib import Path


def main() -> int:
    entry_path = Path(__file__).parent / "entry.txt"
    text = entry_path.read_text(encoding="utf-8")
    if not 1 <= len(text) <= 199:
        raise ValueError(
            f"entry.txt must be 1-199 characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry.txt must not be only whitespace")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
