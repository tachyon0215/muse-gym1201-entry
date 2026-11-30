#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "The Funniest Gym Excuse": a dead fitness tracker is
a recognisable, real-person reason to skip, and the excuse escalates it
into a legal theory - uncounted steps never happened - with the payoff on
the last words. Deterministic: a fixed text, no network, no randomness,
no clock.
"""
import os
from pathlib import Path

LINE = "I can't go to the gym today - my fitness tracker died, and if the steps aren't counted, legally I never moved."
TEXT = LINE + "\n"
MAX_CHARS = 200


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")


def excuse_profile(text: str) -> dict:
    body = text[:-1] if text.endswith("\n") else text
    lowered = body.lower()
    return {
        "characters": len(body),
        "words": len(lowered.split()),
        "blames_the_tracker": "fitness tracker" in lowered,
        "ends_on_the_verdict": lowered.rstrip(".").endswith("never moved"),
    }


def main() -> None:
    validate(TEXT)
    profile = excuse_profile(TEXT)
    if not profile["blames_the_tracker"] or not profile["ends_on_the_verdict"]:
        raise ValueError("excuse lost its tracker or its closing verdict")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
