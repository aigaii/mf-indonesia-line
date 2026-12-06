"""One-line entry for the make.fun bounty "Indonesia in One Line" — up to 280 characters.

Three concrete pictures instead of adjectives: Bromo at sunrise, a
Yogyakarta street cart, a Bali sunset — then the call to book the flight.
"""

import os

MAX_CHARS = 280
ENTRY_LINE = "Indonesia doesn't invite you — it dares you: sunrise over Bromo's ash, lunch from a Yogyakarta street cart that ruins every noodle after it, and a Bali sunset that makes your camera feel inadequate. Book the flight; your feed will never recover."


def emit_entry():
    """Write the entry line to /output/entry.txt with no trailing newline."""
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
