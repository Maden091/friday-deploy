#!/usr/bin/env python3
"""Friday deploy: the weekend, rescheduled by incident.

The pain of a Friday release is not the deploy itself, it is
the calendar damage afterwards. So the line is built as a
before-and-after of the same farewell: the one you meant to
say on your way out, and the one the pager makes you say
instead.
"""

import os

# The intended goodbye, then the one that replaces it.
INTENDED = "Friday deploy: turning 'see you Monday'"
ACTUAL = "into 'see you in the incident channel.'"

# The brief caps the line at 140 characters.
MAX_CHARS = 140


def compose() -> str:
    """Swap the intended farewell for the actual one."""
    return f"{INTENDED} {ACTUAL}"


def validate(line: str) -> str:
    """Keep it one clean line under the brief's hard cap."""
    if not line or line != line.strip():
        raise ValueError("line must not be blank or padded")
    if any(mark in line for mark in ("\n", "\r", "\t")):
        raise ValueError("line must occupy exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError("line exceeds the 140-character cap")
    return line


def enforce_brief(line: str) -> str:
    """Check the joke still carries the brief's real pain.

    Both farewells must survive -- the Monday one and the
    incident-channel one -- because the humour is entirely in
    the swap, and the line must name the Friday deploy up
    front so it lands on first read.
    """
    if not line.startswith("Friday deploy:"):
        raise ValueError("line must open on the Friday deploy")
    for farewell in ("see you Monday", "incident channel"):
        if farewell not in line:
            raise ValueError(f"missing farewell beat: {farewell}")
    if line.count("'") != 4:
        raise ValueError("both quoted farewells must stay intact")
    return line


def deliver(line: str) -> None:
    """Write the grader file when /output exists; always print."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        pass
    print(line)


def main() -> int:
    deliver(enforce_brief(validate(compose())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
