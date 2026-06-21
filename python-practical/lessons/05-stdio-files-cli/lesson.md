# Stdio, Files, and CLI Scripts

## Lesson
Python is often used for small command-line tools and file processing.

Focus on:
- reading from standard input
- writing to standard output and standard error
- parsing command-line arguments
- reading and writing text files
- distinguishing input data from program output

For CLI tools, keep the interface simple and predictable. For file work, use context managers so files are always closed.

Example:
```python
with open("input.txt", "r", encoding="utf-8") as f:
    text = f.read()
```

## Exercise
Write a script that reads lines from standard input, converts them to uppercase, and prints them to standard output.

Extend it so it can also accept a filename argument and read from that file instead.

## Answer
The solution should:
- use `sys.stdin` when no filename is provided
- use `open(..., encoding="utf-8")` for file input
- print transformed lines with `print()`

The CLI should not mix parsing logic with transformation logic.

