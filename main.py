"""What Your Phone Battery Really Thinks of You — make.fun text entry.

Writes one line (21 words) in the voice of a phone battery at 3% judging
its owner, to entry.txt in the output directory. Stdlib only, no network.
"""

import os
from pathlib import Path

ENTRY = (
    "At 3%, a recap: full brightness, two hours of videos, "
    "charger in the next room. But sure, I'm the unreliable one."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
