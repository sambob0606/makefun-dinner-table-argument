import os

LINE = "Ketchup on eggs is not the scandal; grown adults asking for their sandwich crusts cut off is."


def main():
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
