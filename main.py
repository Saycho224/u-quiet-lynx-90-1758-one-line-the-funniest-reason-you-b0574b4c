"""Keys on Strike: write the one-line late excuse to the gate path."""

from pathlib import Path

ENTRY = (
    "I'm running late because my house keys staged a protest "
    "and hid inside the coat I was already wearing."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> str:
    """Return the entry unchanged after checking the sealed gate."""
    assert 1 <= len(entry) <= 200, "entry must be 1 to 200 characters"
    assert entry.strip(), "entry must not be only white space"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    return entry


def main() -> None:
    entry = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
