"""Print the one reply that ends a heated group chat."""

import os

LINE = (
    "Careful: next person to type hosts Sunday lunch for everyone "
    "— Mom just joined, and she's reading this backwards."
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as entry:
            entry.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
