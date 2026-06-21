from __future__ import annotations


def analyze_numbers(values: list[float]) -> dict[str, float | int]:
    raise NotImplementedError("Implement the statistics calculation.")


def main() -> None:
    values = [3, 7, 10]
    print(analyze_numbers(values))


if __name__ == "__main__":
    main()
