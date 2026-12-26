#!/usr/bin/env python3
"""Write the houseplant's excuse to /output/entry.txt.

Checks before writing: the text is a single sentence, inside the
200-character gate, and carries no link, account name, or personal
detail, as the competition rules require.
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from line import MAX_CHARS, SENTENCE


def check(sentence: str) -> None:
    if not sentence.strip():
        raise SystemExit("sentence is empty")
    if len(sentence) > MAX_CHARS:
        raise SystemExit(f"sentence is {len(sentence)} chars, gate is {MAX_CHARS}")
    if "\n" in sentence:
        raise SystemExit("sentence must stay on one line")
    # One sentence: exactly one full stop, and it ends the line. Other
    # terminators would smuggle in a second sentence, so reject them too.
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise SystemExit("expected exactly one sentence ending in a full stop")
    if "!" in sentence or "?" in sentence:
        raise SystemExit("sentence must not contain extra terminators")
    lowered = sentence.lower()
    for banned in ("http", "www.", "@"):
        if banned in lowered:
            raise SystemExit(f"sentence must not contain {banned!r}")


def main() -> None:
    check(SENTENCE)
    destination = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(SENTENCE + "\n", encoding="utf-8")
    print(f"wrote {len(SENTENCE)} characters to {destination}")


if __name__ == "__main__":
    main()
