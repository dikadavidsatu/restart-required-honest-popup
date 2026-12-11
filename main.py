# SPDX-License-Identifier: MIT
"""Restart Required to Update: The Honest One-Line Popup.

make.fun competition u-bryanphan-restart-required-to-update-the-honest-one-38780de7
(program/v1, python3.13). Writes one brutally honest "Restart Required to
Install Updates" popup line to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line was drafted against the judge's brief: wit first, then painful
realism, comedic timing (the restart lands at the worst possible moment),
and vivid specificity (concrete details instead of generic dread). Several
candidates were compared; this one won because it stacks three specific
losses (40 unsaved tabs, a file literally named final_FINAL_v2.docx, a
deadline in one hour), gives the operating system deliberate agency ("We
waited until..."), and lands its punchline in the fake-choice button at the
very end: [Remind me later (we won't)].
"""

import os
import sys

# The entry: one line, 187 characters, inside the 1..199 gate.
ENTRY = (
    "Restart required to install updates. We waited until you had 40 "
    "unsaved tabs open, a file named final_FINAL_v2.docx, and a deadline "
    "in one hour. [Restart now] [Remind me later (we won't)]"
)

MAX_CHARS = 199


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"entry is {len(ENTRY)} chars, must be 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is blank", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Read it back and re-check the gate on the bytes the judge will see:
    # exactly one line, 1..199 characters, not only whitespace.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    text = written.strip()
    if not 1 <= len(text) <= MAX_CHARS or "\n" in text:
        print(f"written entry fails the gate: {len(text)} chars", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} chars to {path} (gate OK)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
