"""Late Line, Big Laugh — make.fun entry.

Writes a single funny excuse for being late to work to /output/entry.txt.
Deterministic, standard library only, no network, no clock, no randomness.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 my cat walked across my laptop and emailed "
    "my boss my resignation, so I spent the morning unsending it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY
    if not (1 <= len(line) <= 140):
        raise ValueError("entry must be 1-140 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError as exc:
        raise SystemExit("failed to write %s: %s" % (OUTPUT_PATH, exc)) from exc


if __name__ == "__main__":
    main()
