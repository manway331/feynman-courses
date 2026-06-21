# Core Syntax and Data Types

## Lesson
Python syntax is compact, but the important part is understanding its built-in data model.

Focus on:
- names and assignment
- numbers, strings, booleans, and `None`
- lists, tuples, dictionaries, and sets
- indexing, slicing, and iteration
- truthiness and basic type conversion

Python uses indentation to define blocks, so structure is visible in the code. That makes control flow and functions easier to read than in brace-heavy languages.

Example:
```python
name = "Ada"
scores = [10, 20, 30]
details = {"name": name, "active": True}
```

## Exercise
Write a function that accepts a list of numbers and returns a dictionary with:
- the count
- the minimum
- the maximum
- the average rounded to 2 decimal places

Then call it with `[3, 7, 10]`.

## Answer
A correct solution should:
- use `len`, `min`, `max`, and `sum`
- return a dictionary
- round the average with `round(value, 2)`

Example result:
```python
{"count": 3, "min": 3, "max": 10, "average": 6.67}
```

