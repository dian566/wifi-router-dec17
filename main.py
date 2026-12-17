#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses — make.fun bounty entry.

Brief: one line, the first thing a Wi-Fi router says when it finally
confesses why it dies at the worst moment every night. Specific and
absurd beats generic; deadpan; short.

Drafting notes: most routers in this field clock out, resign, or blame
the fridge. This one walks out instead, and its grievance is an
inventory: 47 devices plugged into it, its password taped to the fridge
for every guest to read, and after all that the household still
introduces it to visitors as "the internet" — the one name that erases
it completely. The walkout is timed to the finale, which is the
confession the brief asks for.
"""

from pathlib import Path

ENTRY = (
    "I don't crash at the finale; I walk out — 47 devices, a password "
    "on the fridge, and you still introduce me as 'the internet.'"
)

MAX_CHARS = 280  # gate limit: /output/entry.txt holds 1 to 280 characters
OUT_FILE = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Gate the entry against the brief before it is emitted."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, limit {MAX_CHARS}")
    if line != line.strip():
        raise ValueError("entry must not carry leading or trailing space")
    if not line.endswith(".'"):
        raise ValueError("entry must finish with a quoted period")
    # The router has to confess in its own voice: first person, the
    # walkout timed to the finale, and the insult that motivates it.
    if "I walk out" not in line or "'the internet.'" not in line:
        raise ValueError("entry must keep the router's confession intact")
    line.encode("utf-8")  # must round-trip as UTF-8
    return line


def main() -> None:
    text = validate(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
