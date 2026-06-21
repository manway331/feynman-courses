# Control Flow, Functions, and Errors

## Lesson
Control flow in Python is straightforward once the function boundary is clear.

Focus on:
- `if`, `elif`, and `else`
- `for` loops and `while` loops
- `break`, `continue`, and `return`
- function parameters, default values, and keyword arguments
- raising and handling exceptions

Prefer small functions that do one job. Use exceptions for unexpected situations and explicit return values for expected ones.

Example:
```python
def safe_divide(a, b):
    if b == 0:
        raise ValueError("division by zero")
    return a / b
```

## Exercise
Write a function `normalize_name(name)` that:
- strips whitespace
- converts the name to lowercase
- raises `ValueError` if the result is empty

Add a short loop that normalizes a list of names and skips invalid entries.

## Answer
The function should call `strip()` and `lower()`, then check whether the cleaned string is empty.

The loop should use `try` and `except ValueError` to skip bad input cleanly.

