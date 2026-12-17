"""ROLLBACK NEEDS ROLLBACK: 3-word alert, 62 chars, 1 pager, 1 CEO, 1 wedding.

The Funniest Three-Word Production Outage Alert — make.fun entry.
Writes one line (62 chars) to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output). Stdlib only, no network, deterministic.

The alert is exactly three words and recursive: the rollback itself
needs rolling back, so the fix became the incident. The parenthetical
escalates instead of explaining — the fix paged the CEO, and the CEO
is at his own wedding. One scene, one victim, no wasted words.
"""

import os
import sys

ENTRY = "Rollback Needs Rollback (the fix paged the CEO at his wedding)"


def gate(text):
    """Self-checks mirroring the brief: form first, then the laugh."""
    if not text or not text.strip():
        sys.exit("entry text is blank")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be exactly one line")
    if text != text.strip():
        sys.exit("entry must not start or end with whitespace")
    if "  " in text:
        sys.exit("entry must not contain a double space")
    if not 1 <= len(text) <= 140:
        sys.exit("entry must be 1-140 characters, got %d" % len(text))
    if len(text) != 62:
        sys.exit("entry must be exactly 62 characters, got %d" % len(text))
    alert, sep, reason = text.partition(" (")
    if not sep or not reason.endswith(")"):
        sys.exit("entry must end with a parenthetical reason")
    if len(alert.split()) != 3:
        sys.exit("alert must be exactly three words before the parenthesis")
    if alert != "Rollback Needs Rollback":
        sys.exit("alert must be the recursive rollback warning")
    # The parenthetical must escalate with a victim, not explain:
    # the fix paged the CEO, at his own wedding.
    for needle in ("paged", "CEO", "wedding"):
        if needle not in reason:
            sys.exit("parenthetical must keep the escalation: %s" % needle)
    return alert, reason[:-1]


def main():
    alert, reason = gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Re-read and verify the file is exactly the gated text, no newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated text")
    print("wrote %s (%d chars, %d bytes, 1 line, alert=%r, reason=%r)"
          % (path, len(ENTRY), len(data), alert, reason))


if __name__ == "__main__":
    main()
