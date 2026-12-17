#!/usr/bin/env python3
"""Cat's Out-of-Office — one-line auto-reply entry for make.fun.

The bounty gate accepts UTF-8 text of 1 to 200 characters in
/output/entry.txt. This program writes exactly one line: the
out-of-office auto-reply a cat leaves while its owner is on vacation.
The joke is built from real cat behaviour in sequence — the stare,
the pre-pounce butt wiggle, the pounce, and the final bat that sends
the prized object under the fridge, where every important thing in a
cat's house eventually ends up.
"""

import os
from pathlib import Path

# The line itself. Kept as separate beats so each comic step is
# visible and the assembled line can be validated before writing.
OPENING = "Auto-reply: My owner is on vacation."
ACTION = (
    "I read your email, stared at it, wiggled my butt, pounced, "
    "and batted it under the fridge,"
)
PAYOFF = "where this house keeps all its important things."

LINE = f"{OPENING} {ACTION} {PAYOFF}"

MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> None:
    """Fail loudly if the line would break the bounty gate."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"line is {len(line)} characters; gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line with no newline")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing space")
    if not line.strip():
        raise ValueError("line must not be only white space")
    # The subject must be unmistakable on a first read: an auto-reply,
    # an owner away on vacation, and unmistakably feline behaviour.
    lowered = line.lower()
    for required in ("auto-reply", "vacation", "pounced", "fridge"):
        if required not in lowered:
            raise ValueError(f"line is missing required beat: {required!r}")
    line.encode("utf-8")  # gate requires UTF-8 text


def output_path() -> Path:
    """Resolve the output file the way the grader expects.

    MAKEFUN_OUTPUT_DIR wins when set; otherwise the program writes to
    /output/entry.txt. It never writes inside the repository, which
    the grader mounts read-only.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
