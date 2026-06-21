from __future__ import annotations

import sys


def build_greeting(name: str) -> str:
    raise NotImplementedError("Replace this with a greeting string.")


def main() -> None:
    name = sys.argv[1] if len(sys.argv) > 1 else "World"
    print(build_greeting(name))


if __name__ == "__main__":
    main()
