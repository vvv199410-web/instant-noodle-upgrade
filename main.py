"""One Instant Noodle Pack, One Genius Upgrade: to /output/entry.txt.

The upgrade (Gemini revision): drain the broth, stir in a spoon of
peanut butter — instant glossy dan dan noodles that taste like you
own matching bowls and have a 401(k).
"""

import os

# Second pass: the 401(k) closer sells a lifestyle, not just a recipe.
ENTRY = (
    'Drain the broth and stir in a spoon of peanut butter: instant glossy dan dan noodles that taste like you own matching bowls and have a 401(k).'
)


def validate(text):
    """The gate: UTF-8 text of 1 to 180 characters, not only whitespace."""
    assert 1 <= len(text) <= 180, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "peanut butter" in text and "dan dan" in text, "the upgrade ingredient and its result must be named"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
