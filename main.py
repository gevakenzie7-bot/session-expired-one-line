#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one funny, painful "your session has expired, please log in
again" notice (at most 199 characters) to /output/entry.txt.

The joke: the session does not just expire, it makes you redo the
password you reset yesterday, retype a 40-minute form, and then
deletes it the instant you blink.
"""

import os

LINE = (
    "Your session has expired \u2014 please log in again with the password "
    "you reset yesterday, retype the form you spent 40 minutes on, "
    "and watch it vanish the moment you blink."
)

MAX_CHARS = 199


def main() -> None:
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    if "session has expired" not in text.lower():
        raise SystemExit("line must rewrite the expired-session notice")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"line must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
