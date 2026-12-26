#!/usr/bin/env python3
"""Emit the umbrella excuse competition entry as a validated UTF-8 file."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import Final, Sequence

OUTPUT_DEFAULT: Final[Path] = Path("/output/entry.txt")
MIN_CHARS: Final[int] = 1
MAX_CHARS: Final[int] = 200

SUBMISSION_TEXT: Final[str] = (
    "You zipped me damp in your tote for 116 drizzles, "
    "so I flipped inside out in the 8:44 gust over the puddle for ventilation; "
    "Nadia gets the damp blazer."
)


class SubmissionError(ValueError):
    """Raised when the entry text fails competition gate checks."""


@dataclass(frozen=True, slots=True)
class EntryPayload:
    """Immutable competition text bound to UTF-8 and character-length gates."""

    text: str
    min_chars: int = MIN_CHARS
    max_chars: int = MAX_CHARS

    def verified_bytes(self) -> bytes:
        if not self.text.strip():
            raise SubmissionError("Entry text cannot be blank or whitespace only.")
        char_count = len(self.text)
        if not (self.min_chars <= char_count <= self.max_chars):
            raise SubmissionError(
                f"Entry length {char_count} is outside [{self.min_chars}, {self.max_chars}]."
            )
        try:
            encoded = self.text.encode("utf-8", errors="strict")
        except UnicodeEncodeError as exc:
            raise SubmissionError("Entry text is not valid UTF-8.") from exc
        if not encoded:
            raise SubmissionError("Encoded entry payload must be non-empty.")
        return encoded

    def write_to(self, destination: Path) -> int:
        payload = self.verified_bytes()
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(payload)
        return len(self.text)


def parse_args(raw_args: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Write the validated competition entry text to a UTF-8 file."
    )
    parser.add_argument(
        "output_path",
        nargs="?",
        type=Path,
        default=OUTPUT_DEFAULT,
        help="Destination path (default: /output/entry.txt).",
    )
    return parser.parse_args(raw_args)


def run(raw_args: Sequence[str] | None = None) -> int:
    options = parse_args(raw_args)
    entry = EntryPayload(text=SUBMISSION_TEXT)
    entry.write_to(options.output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
