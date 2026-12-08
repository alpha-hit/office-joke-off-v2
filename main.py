#!/usr/bin/env python3
"""Office Joke-Off v2: one sentence about office life, computed from a log.

The joke: the team went "async-first" to kill meetings, and now every
decision costs days of waiting, a pile of threads nobody reads, and exactly
one meeting -- held only to agree they should have just had the meeting.
"""

import os
import sys

# How one ordinary decision actually got made after the team went
# async-first: the waiting, the threads, and the meeting that exists only
# to admit the meeting should have happened in the first place.
DECISION_LOG = [
    ("days", 3, "waiting on replies across time zones"),
    ("threads", 4, "splitting across channels nobody reads"),
    ("meetings", 1, "held only to agree we should have just met"),
]


def count_phrase(name, n):
    """Render one count from the log, singular when the count is one."""
    label = name[:-1] if n == 1 and name.endswith("s") else name
    return f"{n} {label}"


def build_joke():
    """Assemble the single sentence from the decision log's own counts."""
    parts = [count_phrase(name, n) for name, n, _ in DECISION_LOG]
    costs = ", ".join(parts[:-1]) + f", and {parts[-1]}"
    return (
        "We went async-first to kill meetings, so now every decision costs "
        f"{costs} to agree we should have just had the meeting."
    )


def check_joke(joke):
    """The competition's rules: exactly one sentence, under 200 characters."""
    assert joke.count(".") == 1, "the joke must be exactly one sentence"
    assert joke.endswith("."), "the joke must end with a full stop"
    assert len(joke) < 200, f"joke must be under 200 chars, got {len(joke)}"
    assert "3 days" in joke, "the day count must come from the log"
    assert "4 threads" in joke, "the thread count must come from the log"
    assert "1 meeting" in joke, "the meeting count must come from the log"
    return True


def main():
    joke = build_joke()
    check_joke(joke)
    print(joke)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(joke + "\n")
        with open(path, encoding="utf-8") as handle:
            assert handle.read().strip() == joke, "entry.txt read-back mismatch"
    return 0


if __name__ == "__main__":
    sys.exit(main())
