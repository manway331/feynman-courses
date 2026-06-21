from __future__ import annotations


def normalize_name(name: str) -> str:
    raise NotImplementedError("Implement name normalization.")


def normalize_names(names: list[str]) -> list[str]:
    result: list[str] = []
    for name in names:
        try:
            result.append(normalize_name(name))
        except ValueError:
            continue
    return result


def main() -> None:
    names = [" Ada ", " ", "Grace ", "\tLinus"]
    print(normalize_names(names))


if __name__ == "__main__":
    main()
