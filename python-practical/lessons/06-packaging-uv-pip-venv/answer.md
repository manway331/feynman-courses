# Packaging with `uv`, `pip`, and `venv`

The report can be any short formatted string, for example:
```python
def render_report(name: str) -> str:
    return f"Project ready for {name}"
```

Verification:
- run the notebook cell that writes `exercise.py`
- `uv add rich`
- `uv run python exercise.py`
- confirm the report is printed through `rich`
