"""Write the one-line 3 a.m. refactor commit message to /output/entry.txt.

The entry is a single conventional-commit line, exactly 90 characters,
followed by one newline, encoded as UTF-8.
"""

import os

ENTRY = "refactor(maps): straightened every road; three villages now sit conveniently in the river."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
