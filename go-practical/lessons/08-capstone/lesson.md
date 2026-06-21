# Capstone

## Lesson
The capstone combines modules, testing, CLI behavior, and concurrency in one small program.

Build a command-line utility that:
- reads from stdin or a file
- transforms text
- has tests for the core logic
- keeps IO separate from the transformation logic
- uses at least one concurrent step if it helps the design

The best capstone stays small enough to finish, but complete enough to demonstrate real Go habits.

## Exercise
Design a text-processing CLI with tests and a clean package boundary.

Requirements:
1. It should read from stdin or a filename.
2. It should normalize the text.
3. It should keep pure logic separate from IO.
4. It should include tests for the pure function.

## Answer
A strong answer separates the transformation from file and CLI handling and verifies the pure logic with tests.

Verification:
- `go test`
- `go run .`
- confirm the normalized output is stable

