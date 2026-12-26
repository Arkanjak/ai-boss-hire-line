"""One Line to Get Hired by an AI Boss.

Writes the single entry line to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output) and prints it. The line owns a past
hallucination, then proves the fix: docs, tests, shipping, logging.
"""

import os
from pathlib import Path

LINE = (
    "Yes, I hallucinated an entire API once — then I read the docs, "
    "wrote the tests, shipped the real one, and logged the lesson "
    "so I'd never bluff you twice."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
