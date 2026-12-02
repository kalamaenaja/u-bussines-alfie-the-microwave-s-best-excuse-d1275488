#!/usr/bin/env python3
"""Why this file is shaped like a tiny publishing pipeline.

The entry is a single sentence, but the file treats that sentence as a
publishable artifact rather than a print statement. Validation and
publishing are separate jobs on purpose: the sentence is checked for
shape (one line, no stray whitespace, proper ending) before anything
touches the disk, and the publisher only knows how to prepare a
directory and write a file into it. That split is what makes the entry
testable on a laptop — the publisher can be pointed at any temporary
directory instead of the judge's output path — while the sentence itself
lives in exactly one place, so there is never a second copy that can
quietly drift out of sync with the judged text.
"""

import os
import sys
from pathlib import Path

EXCUSE_TEXT = "I'm not broken — I just decided your leftovers deserved a full scenic tour before I served them cold."


class ExcusePublisher:
    """Validates the excuse, then writes it to a chosen directory."""

    def __init__(self, destination: Path) -> None:
        self.destination = destination

    @staticmethod
    def check_excuse(text: str) -> str:
        """Return the text unchanged if it looks like one clean line."""
        if not text or text != text.strip():
            raise ValueError("excuse must be non-empty with no edge whitespace")
        if "\n" in text or "\r" in text:
            raise ValueError("excuse must fit on exactly one line")
        if "—" not in text:
            raise ValueError("excuse lost its em dash")
        if not text.endswith("."):
            raise ValueError("excuse must end with a full stop")
        if len(text.split()) < 10:
            raise ValueError("excuse looks truncated")
        return text

    def publish(self, text: str) -> Path:
        """Write the checked text as entry.txt and return its path."""
        clean = self.check_excuse(text)
        self.destination.mkdir(parents=True, exist_ok=True)
        target = self.destination / "entry.txt"
        target.write_text(clean + "\n", encoding="utf-8")
        return target


def resolve_destination(argv: list[str]) -> Path:
    """Pick the output directory: first argument, then env, then default."""
    if len(argv) > 1:
        return Path(argv[1])
    return Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))


def run(argv: list[str]) -> int:
    publisher = ExcusePublisher(resolve_destination(argv))
    publisher.publish(EXCUSE_TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv))
