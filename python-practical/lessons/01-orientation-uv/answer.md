# Orientation and `uv`

The finished script should print a greeting based on the first command-line argument, or `World` if no argument is provided.

One valid implementation is:
```python
def build_greeting(name: str) -> str:
    return f"Hello, {name}!"
```

Verification:
- `uv run python exercise.py Ada`
- `uv run python exercise.py`
