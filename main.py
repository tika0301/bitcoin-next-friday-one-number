"""Bitcoin Next Friday: One Number, One Reason — entry program.

Writes one price call (at most 160 characters) to /output/entry.txt and
prints it to stdout. The call is dated (Friday, Dec 18, 2026), carries one
exact dollar figure, and gives a single market-driven reason: spot ETF
flows flipped from a $1.8B outflow week to $632M of inflows on Dec 7-8
while the Dec 9 Fed hike was already priced, so the short-covering bounce
off the $40,811 washout low has room to extend into Friday.

The output folder defaults to ``/output`` (the judge sandbox) and can be
redirected with the ``MAKEFUN_OUTPUT_DIR`` environment variable for a local
dry run. Failures go to stderr with a non-zero exit code.
"""

import os
import sys
from pathlib import Path

MAX_LINE_LENGTH = 160

LINE = (
    "Bitcoin closes Friday, Dec 18 at $49,640: ETF flows flipped from "
    "$1.8B of outflows to $632M in, the Dec 9 Fed hike was priced, and "
    "washout shorts still cover."
)


def validate_line(line: str) -> str:
    """Return ``line`` unchanged, or raise if it breaks the bounty rules."""
    if not line or line != line.strip():
        raise ValueError("entry line must be non-empty without outer whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} characters; limit is {MAX_LINE_LENGTH}"
        )
    return line


def write_entry(line: str, out_dir: Path) -> Path:
    """Write ``line`` plus a trailing newline to ``out_dir/entry.txt``."""
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(line + "\n", encoding="utf-8")
    return entry_path


def main() -> int:
    """Validate the line, write it out, and echo it; 0 on success."""
    try:
        line = validate_line(LINE)
        out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
        write_entry(line, out_dir)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
