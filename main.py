"""Write one honest excuse for missing a deadline to /output/entry.txt."""

import os

LINE = (
    "Sorry — I spent the week in meetings about this deadline and answering "
    "everyone else's 'quick' requests, trusting Friday-me to do it; "
    "he was never consulted."
)


def main() -> None:
    # Gate: one line of 1-280 characters.
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
