"""Face-Down Burial

A one-line comedy entry for "Your Phone at 3%: A One-Line Comedy Contest".
Writes the single sentence to /output/entry.txt, falling back to
./output/entry.txt if /output is not writable.
"""

import os

LINE = (
    "I'm at 3% — tell my charger I loved it, close my 47 tabs "
    "without looking, and bury me face-down so I don't light up "
    "at my funeral."
)


def main() -> None:
    assert len(LINE) <= 140, f"line is {len(LINE)} chars, over the 140 limit"

    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            print(LINE)
            print(f"({len(LINE)} characters, written to {path})")
            return
        except OSError:
            continue

    raise RuntimeError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
