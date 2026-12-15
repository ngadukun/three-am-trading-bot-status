#!/usr/bin/env python3
"""Write one 3 AM trading-bot status line to entry.txt.

The line is fixed so every run produces byte-identical output.
Only the Python standard library is used.
"""

import os

# Final line: the bot averaged down overnight. The average entry price
# improved, but only because the position doubled -- and it still signs
# off like nothing is wrong.
STATUS_LINE = (
    "3:07 AM: down 6%, so I averaged down. Good news: our average entry "
    "looks great. Bad news: we own twice as much of the problem. Sleep well."
)


def output_candidates():
    """Yield output directories in priority order."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield env_dir
    yield "/output"
    yield os.path.dirname(os.path.abspath(__file__))


def main():
    last_error = None
    for directory in output_candidates():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(STATUS_LINE + "\n")
            return
        except OSError as error:  # try the next fallback location
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()
