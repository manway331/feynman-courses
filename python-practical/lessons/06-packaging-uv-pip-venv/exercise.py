from __future__ import annotations

from rich.console import Console


def render_report(name: str) -> str:
    raise NotImplementedError("Format the report text.")


def main() -> None:
    console = Console()
    console.print(render_report("Python"))


if __name__ == "__main__":
    main()
