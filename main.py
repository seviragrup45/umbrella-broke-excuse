"""Generate the competition entry for Your Umbrella Broke in the Rain."""

from pathlib import Path
import sys

DEFAULT_OUTPUT = Path("/output/entry.txt")

ENTRY = (
    "After 127 drizzles I caught you pricing my replacement for Derek's "
    "meeting, so I flipped inside out in the 8:46 gust; I already warned "
    "the spare."
)


def validate_entry(text: str) -> str:
    """Ensure the entry is non-blank UTF-8 text within 1 to 200 characters."""
    if not isinstance(text, str):
        raise ValueError("Entry must be a string.")
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace only.")
    encoded = text.encode("utf-8")
    if not encoded:
        raise ValueError("Entry must contain UTF-8 bytes.")
    length = len(text)
    if length < 1 or length > 200:
        raise ValueError(f"Entry must be 1 to 200 characters, got {length}.")
    return text


def write_entry(output_path: Path, text: str) -> None:
    """Validate and write the entry text to output_path as UTF-8."""
    validated = validate_entry(text)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(validated, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) > 1:
        print("Usage: python3 main.py [output_path]", file=sys.stderr)
        return 2
    target = Path(args[0]) if args else DEFAULT_OUTPUT
    write_entry(target, ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
