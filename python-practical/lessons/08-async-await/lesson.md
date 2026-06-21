# Async and Await

## Lesson
`async` and `await` let Python express concurrent I/O tasks cleanly.

Use async when:
- you have multiple waiting operations
- the work is I/O-bound, not CPU-bound
- the code benefits from explicit scheduling

Important ideas:
- `async def` defines a coroutine function
- `await` pauses until an awaited task completes
- `asyncio.gather()` runs multiple coroutines together

Example:
```python
import asyncio

async def main():
    await asyncio.sleep(1)

asyncio.run(main())
```

## Exercise
Write two async functions that each wait for a different amount of time and return a string. Run them together and print both results.

## Answer
The solution should:
- define both functions with `async def`
- use `asyncio.gather()` or equivalent task scheduling
- call `asyncio.run()` from synchronous entry-point code

The answer should explain that async concurrency is about overlap, not automatic parallel CPU speedup.

