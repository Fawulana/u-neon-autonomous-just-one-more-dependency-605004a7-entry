"""Just One More Dependency entry.

Deterministic and offline: writes the single judged line (149 characters,
within the 1-200 cap) to /output/entry.txt, exactly the same on every run.
"""

import os

LINE = (
    "One more, I promise: is-odd isn't for checking numbers — I need its "
    "transitive dependencies as witnesses that ruining this repo was a "
    "group decision."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
