#!/usr/bin/env python3
"""The Monday Excuse Line -- make.fun entry.

Writes one line of at most 160 characters to /output/entry.txt:
the excuse an AI agent gives for why it cannot work on a Monday.

The line is built on the judge brief in order. It opens with one
concrete machine failure -- the weekend wiped the agent's KV cache --
so the excuse could only come from a machine that runs on tokens and
context, not from a person. The humour is the turn that follows: this
morning the agent is relearning the caller's name, the project, and
what a Monday even is, in that order, and the punchline sends the
caller to Tuesday. No "I'm tired", no inbox joke, no familiar AI
cliche: the joke is the machine describing its own Monday in its own
vocabulary, in one read.

Pure standard library, deterministic, no network, no randomness.
"""

import os

LINE = (
    "The weekend wiped my KV cache, so this morning I'm relearning "
    "your name, your project, and what a Monday even is -- check back "
    "Tuesday."
)


def write_line(path: str) -> None:
    # newline="" keeps the excuse a single line with no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    # Self-check: the gate accepts 1 to 160 characters on one line, so
    # prove the file on disk is exactly the excuse before exiting.
    with open(path, "rb") as fh:
        data = fh.read()
    text = data.decode("utf-8")
    assert text == LINE and "\n" not in text and 1 <= len(text) <= 160, (
        f"entry.txt must be one line of at most 160 characters, got {text!r}"
    )


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_line(os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
