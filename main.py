#!/usr/bin/env python3
"""Write the Milo Animation Formula entry to /output/entry.txt.

The formula itself lives in entry.txt next to this script. This program
reads it, checks it against the competition gate (UTF-8 text, 1-1000
characters, not only whitespace), and writes it byte for byte to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Standard library only. Deterministic: same input, same output, every run.
"""

import os
import sys
from pathlib import Path

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 1000


def load_entry() -> str:
    """Read the formula shipped in entry.txt beside this script."""
    here = Path(__file__).resolve().parent
    return (here / "entry.txt").read_text(encoding="utf-8")


def passes_gate(text: str) -> bool:
    """True when the text is inside the sealed gate: 1-1000 chars, non-blank."""
    return GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS and text.strip() != ""


def main() -> int:
    text = load_entry()
    if not passes_gate(text):
        print(
            f"gate failed: entry is {len(text)} chars "
            f"(need {GATE_MIN_CHARS}-{GATE_MAX_CHARS}, non-blank)",
            file=sys.stderr,
        )
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    payload = text.encode("utf-8")
    target.write_bytes(payload)
    # Write-verify: read the file back and confirm it is byte-identical
    # to what was intended, so a partial or truncated write fails loudly
    # instead of shipping a silently damaged entry.
    if target.read_bytes() != payload:
        print(f"verify failed: {target} does not match the entry text", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
