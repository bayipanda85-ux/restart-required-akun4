"""Restart Required to Update: The Honest One-Line Popup — Akun 4 entry.

The popup line is written by this program to /output/entry.txt. The
voice is the operating system itself, smugly honest about what the
restart is about to destroy: 38 unsaved tabs, the presentation the
user is sharing on a live video call, and the spreadsheet they have
already rebuilt three times — all closing forever, with a 10-second
countdown and a cheerful "You're welcome." The joke lands because
every detail is a real nightmare every worker recognises, and the
timing is the worst possible moment: in the middle of a live call.
"""

import os
import sys

# The popup line: one line, 1-199 characters.
# Concrete, countable losses (38 tabs, a live-call presentation, a
# spreadsheet rebuilt three times) over a generic complaint; the smug
# sign-off is the punchline.
ENTRY = (
    "Restart required. Your 38 unsaved tabs, the presentation you are "
    "sharing on a live call, and the spreadsheet you rebuilt three "
    "times will close forever. Restarting in 10 seconds. You're welcome."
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
    # The grader reads the output as another user, so make the file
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
    # The grader reads the output as another user: confirm the file
    # stayed world-readable after the round trip, not just after the write.
    mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        raise ValueError("output mode is %o, expected 0644" % mode)
    print(
        "Wrote %d of %d allowed characters to %s (mode 0644)"
        % (len(ENTRY), MAX_CHARS, path)
    )
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
