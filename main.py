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
    # A single clean line: no tabs, no other control characters, and
    # no doubled spaces from a careless edit to one of the beats.
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in line):
        raise ValueError("line must not contain control characters")
    if "  " in line:
        raise ValueError("line must not contain consecutive spaces")
    # The subject must be unmistakable on a first read: an auto-reply,
    # an owner away on vacation, and unmistakably feline behaviour.
    # The beats must also arrive in comic order — the stare before
    # the butt wiggle, the wiggle before the pounce, and the fridge
    # payoff last — or the joke's cause and effect falls apart.
    lowered = line.lower()
    positions = []
    for required in (
        "auto-reply",
        "vacation",
        "stared",
        "wiggled my butt",
        "pounced",
        "fridge",
    ):
        index = lowered.find(required)
        if index < 0:
            raise ValueError(f"line is missing required beat: {required!r}")
        positions.append(index)
    if positions != sorted(positions):
        raise ValueError("comic beats are out of order")
    line.encode("utf-8")  # gate requires UTF-8 text


def validate_beats() -> None:
    """Check the three beats assemble into LINE with nothing lost.

    Each beat must be non-empty, free of leading/trailing space, and
    joined by exactly one space, so a future edit to a single beat
    cannot silently introduce a doubled space or drop a word at a
    seam. The opening must end a sentence and the payoff must close
    the line with a full stop.
    """
    beats = (OPENING, ACTION, PAYOFF)
    for beat in beats:
        if not beat or beat != beat.strip():
            raise ValueError(f"beat is empty or padded: {beat!r}")
    if " ".join(beats) != LINE:
        raise ValueError("beats do not assemble into the final line")
    if not OPENING.endswith("."):
        raise ValueError("opening beat must end with a full stop")
    if not LINE.endswith("."):
        raise ValueError("line must end with a full stop")


def output_path() -> Path:
    """Resolve the output file the way the grader expects.

    MAKEFUN_OUTPUT_DIR wins when set to a non-blank value; otherwise
    the program writes to /output/entry.txt. It never writes inside
    the repository, which the grader mounts read-only.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return Path(out_dir).expanduser() / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    validate_beats()
    validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    expected = LINE.encode("utf-8")
    path.write_bytes(expected)
    # Read back and compare bytes: the gate judges the file, not our
    # intention, so any truncation or encoding surprise must fail
    # here rather than ship a different line.
    if path.read_bytes() != expected:
        raise OSError(f"written entry does not match expected bytes: {path}")


if __name__ == "__main__":
    main()
