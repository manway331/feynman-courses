# Testing Basics and TDD

## Lesson
TDD is a workflow, not just a testing library choice.

The loop is:
- write a failing test
- write the smallest code that passes
- refactor without changing behavior

`pytest` is a common choice for Python testing because it is concise and readable.

Example test:
```python
def test_add():
    assert add(2, 3) == 5
```

Keep units small enough that they can be tested directly. Avoid writing large untested functions and hoping to cover them later.

## Exercise
Write tests first for a function `slugify(text)` that:
- trims whitespace
- converts to lowercase
- replaces spaces with hyphens

Then implement the function and refactor once the tests pass.

## Answer
The test set should cover:
- leading and trailing whitespace
- uppercase input
- multi-word input

The implementation can use `strip()`, `lower()`, and `replace(" ", "-")`.

