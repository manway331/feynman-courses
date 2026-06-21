# Testing Basics and TDD

The function should pass the tests in `test_slugify.py`.

One valid implementation is:
```python
def slugify(text: str) -> str:
    return text.strip().lower().replace(" ", "-")
```

Verification:
- run the notebook cells that write `slugify.py` and `test_slugify.py`
- `pytest`
- both tests should pass
