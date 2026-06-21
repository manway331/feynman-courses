# Modules, Imports, and Project Layout

## Lesson
Python programs scale by splitting code into modules.

Key points:
- a `.py` file is a module
- `import` loads another module
- `from x import y` imports selected names
- the `__name__ == "__main__"` guard separates script execution from import behavior
- package folders use `__init__.py` when you want explicit package semantics

The important habit is to separate reusable logic from entry-point code.

Example:
```python
def main():
    print("hello")

if __name__ == "__main__":
    main()
```

## Exercise
Split a small greeting script into two files:
- one module that formats a name
- one script that calls `main()`

The script should still run directly from the command line.

## Answer
The reusable formatting function belongs in a module file, and the executable script should import it and call `main()` under the `__name__` guard.

Correct answers keep importable code separate from top-level execution code.

