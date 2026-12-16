"""Write a short rescue plan for a vegetable soup that is far too salty.

Guests are due soon, so the plan favours moves that physically take
salt out of the pot over tricks that only hide it. This program holds
that plan as plain text, verifies it against every size and shape
rule for the entry, and only then writes it to entry.txt -- inside
/output when that directory exists, otherwise in the current folder.
It uses nothing beyond the standard library and never touches the
network, so the same input always produces the same file.
"""

import os
import re
import sys

LINES = [
    "1. Ladle 5 cups of broth into a jug; chill it for tomorrow as seasoning. Keep every vegetable in the pot.",
    "2. Add 5 cups hot water, 1 grated potato, 1 grated carrot and a handful of frozen peas. Simmer 8 minutes.",
    "3. Taste a cooled spoonful. Still harsh? Add 1 cup hot water and simmer 2 minutes more.",
    "4. Stir in 1 teaspoon lemon juice, 1/2 teaspoon sugar and 2 tablespoons cream. Serve at once with plain bread.",
    "Why it works: a big swap truly removes salt, while sweet grated vegetables rebuild the flavour.",
]

ENTRY = "\n".join(LINES) + "\n"

MIN_BYTES = 1
MAX_BYTES = 780
MAX_WORDS = 120
CLOSING_PREFIX = "Why it works:"


def check(text):
    """Raise ValueError unless text fits every entry rule."""
    if not text.endswith("\n") or text.endswith("\n\n"):
        raise ValueError("entry must end with exactly one newline")
    size = len(text.encode("utf-8"))
    if not MIN_BYTES <= size <= MAX_BYTES:
        raise ValueError(
            "entry must be %d-%d UTF-8 bytes, got %d"
            % (MIN_BYTES, MAX_BYTES, size)
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            "entry must have at most %d words, got %d"
            % (MAX_WORDS, len(words))
        )
    rows = text.splitlines()
    if len(rows) < 2 or any(not row.strip() for row in rows):
        raise ValueError("entry needs steps plus a closing line, no blanks")
    if not rows[-1].startswith(CLOSING_PREFIX):
        raise ValueError('last line must start with "%s"' % CLOSING_PREFIX)
    if len(rows[-1]) <= len(CLOSING_PREFIX):
        raise ValueError("closing line must explain something after the prefix")
    steps = rows[:-1]
    for index, row in enumerate(steps, start=1):
        match = re.match(r"^(\d+)\.\s+(.+)$", row)
        if match is None or int(match.group(1)) != index:
            raise ValueError("step %d is not numbered in order" % index)
        if not match.group(2).strip():
            raise ValueError("step %d has no instructions" % index)


def output_path():
    """Prefer the shared /output folder, else the working directory."""
    folder = "/output" if os.path.isdir("/output") else os.getcwd()
    return os.path.join(folder, "entry.txt")


def main():
    check(ENTRY)
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
