"""One Instant Noodle Pack, One Genius Upgrade: to /output/entry.txt.

The upgrade (Gemini round 2): whisk a raw egg yolk with the
seasoning packet before the hot broth goes in — survival rations
turned custard-rich ramen gold.
"""

import os

# Round 2: the yolk does the enriching before the broth lands; keep the order.
ENTRY = (
    "Whisk one raw egg yolk with the seasoning packet before ladling in hot broth, turning a 50-cent survival ration into velvety, custard-rich ramen gold."
)


def validate(text):
    """The gate: UTF-8 text of 1 to 180 characters, not only whitespace."""
    assert 1 <= len(text) <= 180, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "egg yolk" in text and "ramen gold" in text, "the upgrade ingredient and its result must be named"


# The upgrade ships as a single line; the grader reads only entry.txt.
def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
