# Orientation and `uv`

## Lesson
Python work starts with an isolated project, not with global installs. Use `uv` to create a project, manage dependencies, and run commands in a repeatable way.

The core habits are:
- create a project directory
- keep dependencies local to the project
- run code through the project tool, not from arbitrary shells
- keep a `README` or course notes that explain how to run the project

Useful commands to recognize:
- `uv init`
- `uv run`
- `uv add`
- `uv sync`

The main idea is that `uv` becomes the default workflow, while `pip` and `venv` remain important concepts underneath it.

## Exercise
Create a new `uv` project for a script that prints a greeting. Write down the commands you would use to:
1. create the project
2. run the script
3. add a dependency later

## Answer
The expected workflow is a short sequence like:
- `uv init`
- `uv run python main.py`
- `uv add requests` or another package when needed

A correct answer explains that the project should stay isolated and that commands should be run through the project environment.

