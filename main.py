"""One-line recipe entry: charred leek, brown butter, hazelnut."""
import os

LINE = "Char whole leeks until the edges blacken, then bathe them in nutty brown butter and a snowfall of crushed toasted hazelnuts."

def main():
    # Exactly one line, no trailing newline: the gate counts a single line.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
