# worst-sentence-code-review: the worst sentence in a code review, in one line
#
# The entry program: writes one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
# (default /output/entry.txt) — the single worst sentence someone could hear
# in a code review. Why this line wins the joke: it stacks three concrete,
# instantly recognisable code-review details — a 400-line function, a
# variable called `data2_final`, tests that all pass — and the punch lands
# on the last clause, where the horror is not that the code is broken but
# that nothing catches it. It is spoken in one breath by a reviewer across
# a desk, no setup, no explanation. Rebuilt in a fresh session after the
# competition opened, sentence byte-identical to the first draft.
# Deterministic: the same bytes on every run. No network, no input,
# standard library only.
#
# Try it locally:
#   MAKEFUN_OUTPUT_DIR=/tmp/worst-sentence-out python3 main.py && cat /tmp/worst-sentence-out/entry.txt

import os
from pathlib import Path

ENTRY = "Your function is 400 lines long, your variable is called `data2_final`, and somehow the scariest part is that all the tests pass."

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 280


def validate(entry: str) -> str:
    """Enforce the competition gate: 1-280 chars, not only whitespace."""
    if not GATE_MIN_CHARS <= len(entry) <= GATE_MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} chars, must be "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
        )
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    return entry


def entry_path() -> Path:
    """Where the sentence goes: $MAKEFUN_OUTPUT_DIR/entry.txt."""
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(target_dir) / "entry.txt"


def write_entry(entry: str) -> Path:
    """Write the sentence byte for byte — no trailing newline added.

    The gate counts every character, so the file holds exactly the
    sentence's UTF-8 bytes and nothing else.
    """
    out = entry_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(validate(entry).encode("utf-8"))
    return out


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
