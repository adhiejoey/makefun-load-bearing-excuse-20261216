#!/usr/bin/env python3
"""Friday Pays Itself Twice — a one-line excuse that carries weight.

The joke is built like a tiny incident report: a throwaway retry
delay, three payment workers leaning on it, an invoice clock, and
one customer's payroll. Pull the placeholder out and the whole
Friday schedule collapses into a double payment. That measured
chain — 47 seconds, three workers, one payroll — is the proof
the line is load-bearing, and the ambush is saved for the end.

Running this file prints the entry and also stores it as
``entry.txt`` so a grader can read exactly what was printed.
Only the Python standard library is used.
"""

import os
from pathlib import Path

# The entry itself: 192 characters against a 200-character cap.
# Keep this string byte-for-byte; every other part of the file
# exists only to deliver it unchanged. The 47-second figure is
# deliberate: oddly specific numbers read as real incident
# history, where a round "60 seconds" would smell invented.
ENTRY_TEXT = (
    "I hard-coded 'retry after 47 seconds' as a placeholder; "
    "now three payment workers, the invoice clock and one "
    "customer's payroll all schedule around it — remove it "
    "and Friday pays itself twice."
)


def choose_output_folder():
    """Pick where entry.txt belongs for this run.

    An explicit MAKEFUN_OUTPUT_DIR always wins. Otherwise the
    hosted runner's /output folder is used when it exists, and
    a plain local output/ folder is the fallback for a laptop.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    hosted = Path("/output")
    return hosted if hosted.is_dir() else Path("output")


def deliver(text):
    """Write *text* to entry.txt and echo it to stdout.

    The file gets one trailing newline so plain-text tools
    treat it as a well-formed line; stdout shows the entry
    exactly as a reader of the bounty would see it.
    """
    folder = choose_output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    print(text)
    return target


def main():
    # Single responsibility: hand the fixed entry to deliver().
    # No arguments, no input — the same bytes on every run,
    # which is what makes the rehearsal reproducible.
    deliver(ENTRY_TEXT)


if __name__ == "__main__":
    main()
