"""One Line From Your Suitcase After the Trip.

Writes a single deadpan line, spoken by the suitcase, to
/output/entry.txt as UTF-8 text.
"""

import os

LINE = (
    "You sat on me to fit the souvenirs in, then left me unopened "
    "by the door for a week \u2014 the wet swimsuit and I have compared notes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
