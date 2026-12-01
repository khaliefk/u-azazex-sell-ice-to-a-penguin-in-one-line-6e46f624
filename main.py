import os

LINE = (
    "Sir, your chick lives on your feet, 400 neighbors hear every squawk, and your "
    "love life depends on a pebble. This floe adds a nursery, privacy, and a "
    "belly-slide home. Act fast, it's melting."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
