# Capstone

The capstone should keep text normalization in a pure function.

One valid implementation is:
```python
def normalize_text(text: str) -> str:
    return " ".join(text.split()).lower()
```

Verification:
- run the notebook cell that writes `exercise.py`
- `python exercise.py`
- `python exercise.py input.txt`
- confirm the normalized output is the same regardless of input source
