#!/usr/bin/env python3
"""Last Words at One Percent -- make.fun program/v1 entry.

The battery's dying line, spoken to its owner at 1% before the screen
goes black. The program writes exactly one line of plain text to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line: concrete, specific, and sting-tailed. The battery kept 47 tabs,
3 alarms, and the owner's ex's 2 a.m. texts alive -- and the owner could
not hold a charger for five minutes.
"""

import os

LINE = "1%. I held 47 tabs, 3 alarms, and your ex's 2 a.m. texts \u2014 and you couldn't hold a charger for five minutes."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    if not (1 <= len(LINE) <= 200):
        raise SystemExit("entry line must be 1-200 characters")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line")
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    # Verify the round-trip: what the judge will read must be exactly
    # the line above, one line, no trailing newline, valid UTF-8.
    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written != LINE:
        raise SystemExit("entry.txt does not match the intended line")
    print(f"wrote {len(written)}-character entry to {path}")


if __name__ == "__main__":
    os.umask(0o022)
    main()
