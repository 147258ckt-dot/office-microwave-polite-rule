"""Write the one polite office-microwave rule to /output/entry.txt."""

import pathlib

RULE = (
    "Dearest colleague, please rescue your lunch at the first beep; "
    "by the third, we worry it has been abandoned and is learning to raise itself."
)

ENTRY_NAME = "entry.txt"


def write_entry() -> None:
    # The grader reads this file as another user, so keep it world-readable.
    output_dir = pathlib.Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / ENTRY_NAME
    target.write_text(RULE + chr(10), encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    write_entry()
