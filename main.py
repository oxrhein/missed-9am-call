"""One believable, funny line for missing the 9 AM call.

No alarm clock, no traffic. The antagonist is a neighbour's toddler,
the scene is a toy oven, and the phone only becomes findable once it
has finished being baked. It is the kind of morning a real person
could actually have lived, which is what makes it forgivable — and
the call, cruelly, was the timer going off.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry — my neighbour's toddler hid my phone in her toy oven, "
    "and it only rang once it was 'baked'."
)


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
