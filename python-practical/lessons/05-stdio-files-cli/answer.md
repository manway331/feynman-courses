# Stdio, Files, and CLI Scripts

The transformation should be a small pure function:
```python
def transform_line(line: str) -> str:
    return line.upper()
```

Verification:
- run the notebook cell that writes `exercise.py`
- `python exercise.py`
- `python exercise.py input.txt`
- confirm the lines are uppercased in both cases
