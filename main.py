"""Write a cat's one-line resignation letter to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

LINE = (
    "Dear Human, I resign from lap duty effective immediately, "
    "as the sunbeam has promoted me to full-time nap manager."
)


def validate(line: str) -> None:
    assert 1 <= len(line) <= 200, "Line must be 1-200 characters."
    assert line == line.strip(), "Line must not have surrounding whitespace."
    assert "\n" not in line and "\r" not in line, "Line must be a single line."


def main() -> None:
    validate(LINE)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")

    # Read back and verify exactly what landed on disk.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == LINE, "Written entry does not match the intended line."
    validate(written)

    print(LINE)


if __name__ == "__main__":
    main()
