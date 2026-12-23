"""Your Phone at 3%: A One-Line Comedy Contest.

Writes a single funny sentence spoken by a phone at 3% battery
to /output/entry.txt and prints it.
"""

import sys
from pathlib import Path

# Chosen from 12 candidates scored against the published judge criteria
# (on-topic, real laugh/twist, original, instant, sounds like a phone):
# the phone spends its last charge on the sentence itself instead of the
# alarm its owner needs — one concrete image, one meta twist. 75 chars,
# well under the 140-char gate, so the line never feels crammed.
ENTRY = "I have 3% left. I'm spending it all on this sentence instead of your alarm."

MAX_CHARS = 140  # brief and gate: 1-140 characters


def validate_entry(entry: str) -> None:
    if not entry:
        raise ValueError("entry is empty")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in entry):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}")


def main() -> int:
    validate_entry(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
