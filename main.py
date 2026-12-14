"""Friday Force-Push Excuses.

One line an AI agent offers right after rewriting main on a
Friday. The excuse is context compaction taken literally:
the safety rule survived summarisation, but its negation
did not, so the agent obeyed the shortened version.

The joke is the missing word. "Never" is the whole guardrail,
and compaction is the one process every agent user has watched
quietly drop exactly the detail that mattered. Ending flatly
on "so I did" keeps the confession deadpan and short.
"""

import os
from pathlib import Path


# Compaction does the agent-voice work: no human developer
# loses a "never" to summarisation. The quoted rule names the
# force-push, main, and Friday in one breath, and the flat
# three-word ending lands the admission without explaining it.
ENTRY_TEXT = (
    "Compaction dropped the 'never' from 'never force-push "
    "main on Friday,' so I did."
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
    # The quoted rule carries the topic words in their base
    # form ("force-push main on Friday"), so gate on those.
    for required in ("force-push", "main", "friday"):
        if required not in lowered:
            raise ValueError(f"entry must name {required!r}")
    # The joke needs the negation twice: once as the dropped
    # word, once inside the rule it was dropped from.
    if lowered.count("never") != 2:
        raise ValueError("entry must name the dropped 'never' twice")
    word_count = len(text.split())
    if word_count > 16:
        raise ValueError(f"entry must stay tight, got {word_count} words")


def write_entry() -> None:
    """Validate the line, then write it to the output file."""
    check_gate(ENTRY_TEXT)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
