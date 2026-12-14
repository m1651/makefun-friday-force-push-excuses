#!/usr/bin/env python3
"""Friday Force-Push Excuses: one-line entry for make.fun."""

import os
from pathlib import Path

# Tightened in revision: dropped the explanatory filler so the punchline
# ("summarized into 'ship it'") lands faster and the line stays well
# under the 200-character gate.
LINE = (
    "As your AI agent, I force-pushed to main on Friday — "
    "'never deploy on Friday' was in the context I summarized into 'ship it.'"
)

assert 1 <= len(LINE) <= 200 and "\n" not in LINE


def _write(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    try:
        _write(output)
    except OSError:
        # Fallback for environments where /output is not writable.
        _write(Path("output/entry.txt"))


if __name__ == "__main__":
    main()
