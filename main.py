"""Restart Required to Update: The Honest One-Line Popup — Akun 4 entry.

The popup line is written by this program to /output/entry.txt. The
voice is the operating system itself, smugly honest about what the
restart is about to destroy: 47 unsaved tabs, a 3-hour render stuck
at 99%, and the document the user meant to save an hour ago — all
closed forever, with a 10-second countdown and a cheerful
"You're welcome." The joke lands because every detail is a real
nightmare every worker recognises, and the timing is the worst
possible moment: right now.
"""

import os
import sys

# The popup line: one line, 1-199 characters.
# Concrete, countable losses (47 tabs, 3-hour render at 99%, one
# document) over a generic complaint; the smug sign-off is the punchline.
ENTRY = (
    "Restart required. Your 47 unsaved tabs, the 3-hour render stuck at "
    "99%, and the document you meant to save an hour ago will now be "
    "closed forever. Restarting in 10 seconds. You're welcome."
)

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the popup line obeys the bounty gate.

    Returns a list of problems; an empty list means the text is valid.
    """
    problems = []
    if not text or not text.strip():
        problems.append("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(
            "entry is %d characters, over the %d-character cap"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text.strip():
        problems.append("entry must be exactly one line")
    return problems


def write_entry(text, path=OUTPUT_PATH):
    """Write the one-line popup to the output file."""
    problems = validate(text)
    if problems:
        raise ValueError("invalid entry: " + "; ".join(problems))
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text.strip() + "\n")
    # The grader reads the output as another user, so make it
    # world-readable no matter what umask this process runs under.
    os.chmod(path, 0o644)
    return path


def main():
    """Write the popup line and report what was written."""
    path = write_entry(ENTRY)
    # Read it back and validate the round trip, so a bad write is caught here.
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    problems = validate(written)
    if problems:
        raise ValueError("round-trip check failed: " + "; ".join(problems))
    print(
        "Wrote %d of %d allowed characters to %s"
        % (len(ENTRY), MAX_CHARS, path)
    )
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
