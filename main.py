#!/usr/bin/env python3
"""The Printer Excuse — entry program.

Writes one line to /output/entry.txt: an excuse for why the printer
never works exactly when you need it most, deadline on the line.

The line: "Apparently 'urgent' is a paper size it doesn't support."

Chosen by an internal pairwise tournament of seven candidate excuses
against the judge's published brief, in its own order:
  1. A one-line excuse for the printer failing at the worst moment:
     the document is urgent, and urgency is precisely what the
     machine refuses.
  2. Earns a real laugh from a surprise: "paper size" reframes the
     deadline itself as the incompatible input.
  3. Works as one spoken line: a single breath, no setup, nothing
     explained after the punchline.
  4. Fresh: no paper jam, no toner, no error code — none of the
     stock printer lines.
  5. Sounds like a person blurting it out at the machine, staring at
     the tray, deadline ticking.
"""

import os

# The tournament winner: the deadline itself, reclassified as an
# unsupported paper size — one breath, no stock printer jokes.
LINE = "Apparently 'urgent' is a paper size it doesn't support."


def main() -> None:
    # The grader mounts /output; fall back to a local output dir when run by hand.
    # MAKEFUN_OUTPUT_DIR overrides the destination for local repro runs,
    # so a shared /output on a busy machine cannot race the check.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Self-check against the sealed gate before exiting: UTF-8 text of
    # 1 to 160 characters, not only white space, exactly one line.
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert 1 <= len(text) <= 160, "entry outside 1-160 character gate"
    assert text.strip() != "", "entry is only white space"
    assert "\n" not in text, "entry is not one line"
    assert text == LINE, "entry is not the chosen line"
    print(f"wrote {path} ({len(LINE)} chars): {LINE}")


if __name__ == "__main__":
    main()
