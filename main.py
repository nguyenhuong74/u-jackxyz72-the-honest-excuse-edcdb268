#!/usr/bin/env python3
"""The Honest Excuse.

Write one honest, boss-acceptable excuse for missing a deadline
to /output/entry.txt.
"""

from pathlib import Path

# The confession is deliberately small and specific: no traffic, no
# sick pet, just productive-looking avoidance of one embarrassing
# question -- and Tuesday makes the delay painfully concrete.
EXCUSE = (
    "Sorry it's late: I kept fixing things that already worked because "
    "the one part I didn't understand felt too embarrassing to ask about on Tuesday."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Return text if it satisfies the entry gate, else raise ValueError.

    The gate is UTF-8 text of 1-280 characters that is not only
    whitespace. This entry additionally enforces a single line with
    no control characters, since the excuse must land as one line.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
    # Fail loudly rather than writing something that is not valid UTF-8.
    text.encode("utf-8")
    return text


def main() -> None:
    """Write the validated excuse, deterministically, with one newline."""
    text = validate(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
