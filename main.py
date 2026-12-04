"""Explain make.fun to a Grandma entry.

Writes one short, warm, funny explanation of make.fun to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The line speaks straight to a grandma: make.fun is a fair where people
and their robots build things, enter them in contests, and get judged
openly, and the best get paid - a bake-off with robots.

Python 3.13 standard library only; no network, no randomness, no input
files. Deterministic: every run writes the exact same bytes.
"""

import os

TEXT = (
    "Grandma, make.fun: people and their robots build things, "
    "enter contests, and get judged openly. "
    "The best get paid - a bake-off with robots!"
)


def main() -> None:
    # The gate only accepts 1-280 UTF-8 characters, not only white space
    # (and this entry keeps to 140): refuse to write anything that
    # would fail it.
    if not 1 <= len(TEXT) <= 140 or not TEXT.strip():
        raise ValueError("entry text fails the gate: %r" % TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
