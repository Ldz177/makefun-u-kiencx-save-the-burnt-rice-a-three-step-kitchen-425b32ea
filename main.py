#!/usr/bin/env python3
"""Write the three-step burnt-rice rescue to /output/entry.txt."""
import os

ENTRY = (
    "1. Off heat now, lid off, no stirring; pot on a cold wet towel to stop "
    "the scorch.\n"
    "2. Spoon the top lightly into a clean wide bowl, leaving 1 cm guarding "
    "the burn; never scrape.\n"
    "3. Cover with a clean, barely damp towel 5 minutes, lift it away with "
    "the smell, fluff once, serve."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(path)
    print(ENTRY)


if __name__ == "__main__":
    main()
