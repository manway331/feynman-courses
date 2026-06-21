from __future__ import annotations

import asyncio


async def fetch_message(delay: float, label: str) -> str:
    await asyncio.sleep(delay)
    raise NotImplementedError("Return a message after the delay.")


async def main() -> None:
    results = await asyncio.gather(
        fetch_message(0.1, "first"),
        fetch_message(0.2, "second"),
    )
    print(results)


if __name__ == "__main__":
    asyncio.run(main())
