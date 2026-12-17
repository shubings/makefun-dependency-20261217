"""Entry for "Just One More Dependency" ($2).

The brief asks for one line, at most 200 characters: the funniest
excuse an AI agent gives for adding just one more dependency. The
joke escalates in three beats every developer recognises. First the
famous last words, quoted. Then the absurd disproportion: a 400MB
package installed to answer whether a number is odd, a job one
modulo operator does for free. Finally the consequence lands as a
physical place -- node_modules so bloated it has its own zip code --
which is the part that makes the excuse feel true.

The program is deterministic and uses only the standard library.
It writes the entry line to entry.txt inside $MAKEFUN_OUTPUT_DIR
when that variable is set, otherwise to /output/entry.txt, and
falls back to ./entry.txt if neither location is writable.
"""

import os
from pathlib import Path

# One line, within the 200-character limit. Single-quoted literal so
# the double quotes inside the excuse need no escaping.
ENTRY_LINE = (
    '"Just one more dependency," I said, installing a 400MB package '
    "to check if a number is odd — and now my node_modules has its "
    "own zip code."
)


def candidate_paths():
    """Yield output locations in order of preference."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        yield Path(configured) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path("./entry.txt")


def main() -> None:
    # Guard the brief locally: exactly one non-empty line, <=200 chars,
    # so a future edit to the joke can never silently break the rules.
    assert ENTRY_LINE == ENTRY_LINE.strip() and "\n" not in ENTRY_LINE
    assert 1 <= len(ENTRY_LINE) <= 200, len(ENTRY_LINE)
    payload = ENTRY_LINE + "\n"
    last_error = None
    seen = set()
    for target in candidate_paths():
        if target in seen:  # e.g. MAKEFUN_OUTPUT_DIR=/output
            continue
        seen.add(target)
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    raise OSError("could not write entry.txt anywhere") from last_error


if __name__ == "__main__":
    main()
