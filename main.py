import os

ENTRY = (
    'Crack an egg into the last 30 seconds, add a slice of cheese and a spoon of chili crisp: the broth turns into a creamy, spicy tonkotsu impression for nine cents.'
)


def main():
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
