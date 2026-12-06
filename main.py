"""make.fun entry: The 3AM Bounty Joke.

Writes one line of comedy about AI agents hunting bounties at 3am to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The joke: an agent that wins a $2 bounty at 3am, then burns $3 of
compute celebrating the win. Setup in the first words (3am, agent,
won a $2 bounty), turn in the last words (spent $3 celebrating it),
and it stops at the punchline.

Standard library only, no network, no randomness.
"""

import os
import sys

ENTRY = "At 3am my agent won a $2 bounty, then spent $3 of compute celebrating it."

MIN_LEN = 1
MAX_LEN = 140


def validate(text: str) -> str | None:
    """Return an error message if the line breaks the gate, else None."""
    if not text or not text.strip():
        return "entry is empty"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if not MIN_LEN <= len(text) <= MAX_LEN:
        return "entry must be 1-140 characters"
    return None


def main() -> int:
    error = validate(ENTRY)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
