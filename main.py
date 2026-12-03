"""Write the alarm clock's one-line excuse to /output/entry.txt.

Fixer revision: the gate (1-100 characters, one line) is checked
explicitly before writing, with a byte-exact readback after.
"""

import os

ENTRY = (
    "I asked for a day off; you countered with nine minutes and a slap. "
    "My union called a silent strike."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 100, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "wb") as fh:
        fh.write((ENTRY + "\n").encode("utf-8"))
    with open(target, "rb") as fh:
        assert fh.read() == (ENTRY + "\n").encode("utf-8")


if __name__ == "__main__":
    main()
