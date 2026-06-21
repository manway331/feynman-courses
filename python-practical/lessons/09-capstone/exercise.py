from __future__ import annotations

import sys
from pathlib import Path


def normalize_text(text: str) -> str:
    raise NotImplementedError("Normalize the text for the capstone.")


def read_text(source: str | None) -> str:
    if source is None:
        return sys.stdin.read()
    return Path(source).read_text(encoding="utf-8")


def main() -> None:
    source = sys.argv[1] if len(sys.argv) > 1 else None
    print(normalize_text(read_text(source)))


if __name__ == "__main__":
    main()
