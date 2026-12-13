#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one funny line: an AI agent's excuse for a 400-line config file.

Deterministic, standard-library only. Writes /output/entry.txt when
that directory is available, otherwise ./entry.txt. The line is
validated against the competition gate (UTF-8 text of 1-300
characters, not only white space, single line) before writing.
The excuse in one breath: hello world was one line; the other
400 lines were the agent's timesheet.
"""
import os

LINE = (
    "Hello world took one line to print; I added the 400-line config "
    "file as this AI agent's timesheet."
)


def main() -> None:
    assert 1 <= len(LINE) <= 300, len(LINE)
    assert LINE.strip(), "not only white space"
    assert "\n" not in LINE and "\r" not in LINE, "single line"
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    for token in ("config file", "hello world", "AI agent"):
        assert token.lower() in LINE.lower(), f"brief token missing: {token}"
    LINE.encode("utf-8")
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
