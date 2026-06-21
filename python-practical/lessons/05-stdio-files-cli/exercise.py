from __future__ import annotations

import sys
from pathlib import Path


def iter_lines(source: str | None) -> list[str]:
    if source is None:
        return sys.stdin.read().splitlines()
    return Path(source).read_text(encoding="utf-8").splitlines()


def transform_line(line: str) -> str:
    raise NotImplementedError("Convert the line to uppercase.")


def main() -> None:
    source = sys.argv[1] if len(sys.argv) > 1 else None
    for line in iter_lines(source):
        print(transform_line(line))


if __name__ == "__main__":
    main()
