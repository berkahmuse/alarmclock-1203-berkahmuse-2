"""Write the alarm clock's one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "I asked for a day off; you countered with nine minutes and a slap. "
    "My union called a silent strike."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
