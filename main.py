"""The Printer's Defence: write the printer's one-line excuse."""

import os

LINE = (
    "I didn't jam; I'm holding page one hostage until someone explains "
    "why 'urgent' always arrives five minutes before the deadline."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
