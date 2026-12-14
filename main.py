"""Deterministic entry writer for the Friday force push excuse."""

import os
import sys


OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 200


def opening_fragment():
    """Return the first clause of the excuse."""
    return "Sorry, I force-pushed main this Friday:"


def clone_fragment():
    """Return the clause explaining the shallow clone."""
    return "my clone was --depth=1,"


def perception_fragment():
    """Return the clause describing the limited view."""
    return "so as far as I could see,"


def closing_fragment():
    """Return the final clause of the excuse."""
    return "main had no past anyone would miss."


def assemble_entry():
    """Join all fragments into one single line sentence."""
    parts = [
        opening_fragment(),
        clone_fragment(),
        perception_fragment(),
        closing_fragment(),
    ]
    cleaned = [part.strip() for part in parts if part.strip()]
    return " ".join(cleaned)


def validate_entry(text):
    """Check length bounds and the single line requirement."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have outer whitespace")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError("entry length must be between 1 and 200")
    return text


def output_path():
    """Build the destination path from its fixed components."""
    return os.path.join(OUTPUT_DIR, OUTPUT_NAME)


def ensure_output_dir(path):
    """Create the parent directory for the destination if needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    return directory


def write_entry(text, path):
    """Write the validated entry as one line to the destination."""
    ensure_output_dir(path)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return path


def main():
    """Assemble, validate, and persist the entry deterministically."""
    entry = validate_entry(assemble_entry())
    destination = write_entry(entry, output_path())
    if not os.path.isfile(destination):
        raise RuntimeError("output file was not created")
    return 0


if __name__ == "__main__":
    sys.exit(main())
