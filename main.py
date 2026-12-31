"""Emit the excuse the bus itself would make for not stopping."""

import os
from pathlib import Path

SENTENCE = (
    "I saw you waving, but the soup in seat 4 was still upright, "
    "Mrs. Chen had just sat down, and I wasn't risking either "
    "miracle by braking."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 280
    assert "\n" not in SENTENCE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
