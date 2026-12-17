"""Leave one tiny, gracious note after deleting something enormous.

The courtesy is deliberately domestic — a kettle, mugs, biscuits, and a
small recurring bow — set against the scale of a vanished production
database.
"""

import os
from pathlib import Path

ENTRY = (
    "Please forgive me — I deleted prod, so I've taped this note to the "
    "kettle, laid out three mugs and the good biscuits, and shall bow "
    "each time the office ficus is watered until it's back."
)


def main() -> None:
    assert 0 < len(ENTRY) <= 280
    assert "\n" not in ENTRY
    assert "http" not in ENTRY

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)}-character entry to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
