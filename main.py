"""One Instant Noodle Pack, One Genius Upgrade: to /output/entry.txt.

The upgrade: crack an egg in at minute two and let the broth poach it
silky — plus a knob of butter for a restaurant-grade finish.
"""

import os

ENTRY = (
    'Crack an egg into the last 30 seconds, add a slice of cheese and a spoon of chili crisp: the broth turns into a creamy, spicy tonkotsu impression for nine cents.'
)


def validate(text):
    """The gate: UTF-8 text of 1 to 180 characters, not only whitespace."""
    assert 1 <= len(text) <= 180, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
