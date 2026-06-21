# Packaging with `uv`, `pip`, and `venv`

## Lesson
Modern Python packaging is easiest to understand if you separate the concepts:
- `venv` creates an isolated environment
- `pip` installs packages into that environment
- `uv` streamlines environment, dependency, and project management

In practice, `uv` is the day-to-day tool, but understanding `venv` and `pip` helps when reading documentation or working in older projects.

Useful ideas:
- lockfiles capture repeatable dependency resolution
- project metadata belongs in the project root
- dependencies should be declared, not installed ad hoc

## Exercise
Start a small project that depends on one third-party package. Record:
1. how you would create the environment
2. how you would add the dependency
3. how you would run the project after syncing

## Answer
The expected answer should mention:
- a project environment created by `uv`
- dependency declaration through `uv add`
- repeatable execution through `uv run`

The student should also be able to explain what `venv` and `pip` do underneath the workflow.

