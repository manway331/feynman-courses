# Capstone

## Lesson
The capstone combines the course topics into one small project.

Build a command-line utility that:
- accepts input from a file or standard input
- transforms text
- is organized as a small package
- uses tests written before implementation
- runs through `uv`

Good capstone projects are small enough to finish, but large enough to require structure.

## Exercise
Design a text-processing CLI with these behaviors:
- it reads lines from stdin or a file
- it normalizes the text
- it has tests for the main transformation function
- it exposes a command-line entry point

Write the test cases before writing the implementation.

## Answer
A solid answer should include:
- a small pure function for transformation
- a thin CLI wrapper around input and output
- tests for the pure function
- package structure that keeps the CLI separate from core logic

If the learner can explain the boundary between testable logic and IO, they have succeeded.

