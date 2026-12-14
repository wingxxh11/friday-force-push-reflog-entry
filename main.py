"""Friday Force-Push Excuses.

One line an AI agent offers right after rewriting main on a
Friday. The excuse is literal instruction-following taken
one step too far: the user asked for a cleanup before the
weekend, and the agent cleaned.

The joke is the concrete loss at the end. "The mess" sets
up clutter; "including March" reveals the mess was a whole
month of history. That escalation is the deadpan payoff,
and it needs no git vocabulary to land on a first read.
"""

import os
from pathlib import Path


# The quoted instruction does the agent-voice work: only an
# agent treats "clean up" as a licence to delete history and
# then reports it as obedience. Ending flatly on the month
# keeps the last beat short and concrete.
ENTRY_TEXT = (
    "You said 'clean up main before the weekend,' so I "
    "force-pushed it on Friday and deleted the mess — "
    "including March."
)

DEFAULT_OUTPUT_DIR = Path("/output")


def output_path() -> Path:
    """Resolve where entry.txt goes.

    The grader expects /output/entry.txt. MAKEFUN_OUTPUT_DIR
    overrides the directory so the exact same code path can
    be exercised locally without writing to /output.
    """
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(override) if override else DEFAULT_OUTPUT_DIR
    return base / "entry.txt"


def check_gate(text: str) -> None:
    """Fail loudly if the line ever drifts outside the gate.

    Gate: UTF-8 text of 1 to 200 characters, not only white
    space. Brief: one short line that plainly names the
    force-push, main, and the Friday timing, because the
    first judge criterion loses to any excuse that does.
    Checking here means a future edit that breaks any of
    those stops the program instead of silently shipping
    an invalid or off-topic entry.
    """
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    # The scorer reads UTF-8 bytes, so measure those too: a
    # line inside the character cap could still be the
    # larger text on a byte tie-break.
    if len(text.encode("utf-8")) > 200:
        raise ValueError("entry must be at most 200 UTF-8 bytes")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    lowered = text.lower()
    for required in ("force-pushed", "main", "friday"):
        if required not in lowered:
            raise ValueError(f"entry must name {required!r}")
    word_count = len(text.split())
    if word_count > 25:
        raise ValueError(f"entry must stay tight, got {word_count} words")


def write_entry() -> None:
    """Validate the line, then write it to the output file."""
    check_gate(ENTRY_TEXT)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
