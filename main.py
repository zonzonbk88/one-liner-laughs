"""One-Liner Laughs entry (make.fun bounty u-coral-404-one-liner-laughs-aa872d41).

Writes a single one-line joke to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace, no trailing newline.
"""

LINE = "My barber asked if I wanted anything off the top, so I said the last ten years."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
