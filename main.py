#!/usr/bin/env python3
"""Write the funniest one-line late excuse to /output/entry.txt."""

import os
import sys

ENTRY = "Sorry I'm late \u2014 my Roomba trapped me in the bathroom, and I had to negotiate with a very determined disk."


def validate(text: str) -> None:
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    # Must be valid UTF-8 (encodable without errors) and carry no BOM.
    encoded = text.encode("utf-8", errors="strict")
    if encoded.startswith(b"\xef\xbb\xbf"):
        raise ValueError("entry must not start with a UTF-8 BOM")
    if not (1 <= len(text) <= 160):
        raise ValueError(f"entry length {len(text)} not in 1..160")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    # Reject control characters (other than none expected in a one-liner)
    # and double spaces, which usually indicate a copy/paste accident.
    for ch in text:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError(f"entry contains control character U+{ord(ch):04X}")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")


def output_path() -> str:
    primary = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(primary), exist_ok=True)
        # Probe writability.
        probe = os.path.join(os.path.dirname(primary), ".write_probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return primary
    except OSError:
        fallback = os.path.join(".", "output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        return fallback


def main() -> int:
    validate(ENTRY)
    path = output_path()
    # Write atomically: write to a temp file in the same directory, fsync,
    # then os.replace() it into place so a crash never leaves a partial file.
    # Content is exactly the entry bytes, with no trailing newline.
    data = ENTRY.encode("utf-8")
    directory = os.path.dirname(os.path.abspath(path))
    tmp_path = os.path.join(directory, ".entry.txt.tmp")
    try:
        with open(tmp_path, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, path)
    except OSError:
        try:
            os.remove(tmp_path)
        except OSError:
            pass
        raise
    # Verify at the byte level, not just as decoded text, so stray
    # newlines, BOMs, or encoding drift are caught.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        print("Verification failed: read-back bytes do not match entry", file=sys.stderr)
        return 1
    print(f"Wrote {len(ENTRY)} chars ({len(data)} bytes) to {path} and verified exact match.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
