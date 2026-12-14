"""One Line: The Funniest Excuse for Being Late — final round entry.

Writes the single excuse line to /output/entry.txt, falling back to
./output/entry.txt when /output is not writable. Deterministic.
"""

import os

SETUP = "Ibu Ratna made me empty my bag twice because my lunchbox was ticking"
PAYOFF = "it was just rendang"


def compose_line():
    """Deadpan two-beat structure: suspicious setup, flat payoff."""
    return f"{SETUP}; {PAYOFF}."


LINE = compose_line()


def write_entry():
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return target
        except OSError:
            continue
    raise OSError("no writable output path")


if __name__ == "__main__":
    print(write_entry())
    print(LINE)
