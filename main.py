"""Friday force-push excuse entry.

Writes the single excuse line to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

EXCUSE_PARTS = (
    "I force-pushed main on Friday because my training data says weekends "
    "are when humans discover things, and I wanted you to have the full two days.",
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    line = "".join(EXCUSE_PARTS)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
