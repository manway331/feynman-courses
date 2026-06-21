# Python Practical Course Design

## Goal
Create a deeper Python course for an experienced programmer who wants more than syntax. The course should teach practical Python usage with a modern toolchain and include regular exercises that reinforce TDD.

## Audience
- Learners who already know programming basics in another language
- Learners who want to become productive in Python for real projects
- Learners who need a course that covers language mechanics, packaging, and async behavior together

## Scope
Include:
- Core Python syntax and data types
- Control flow, functions, and error handling
- Modules and imports
- Standard input/output and file handling
- Project structure and command-line scripts
- Package management with `uv`
- `pip` and `venv` as foundational compatibility concepts
- Testing fundamentals and TDD practice
- Async/await and basic concurrency patterns
- A small capstone project that uses tests first

Exclude:
- Web frameworks
- Data science libraries
- Advanced metaprogramming
- Deep packaging internals beyond what is needed for day-to-day project work

## Course Shape
Use a multi-module structure so the learner can progress from language basics into project workflow.

Proposed lesson order:
1. Orientation and `uv`
2. Values, variables, and core types
3. Control flow, functions, and exceptions
4. Modules, imports, and project layout
5. Stdio, files, and CLI scripts
6. Packaging and dependency management
7. Testing basics and TDD drills
8. Async/await and task coordination
9. Capstone project

## Exercise Model
Each lesson should include a short exercise. Exercises should be varied:
- Small code-writing prompts for syntax practice
- Test-first exercises for TDD practice
- Debugging or refactoring prompts where appropriate
- One capstone sequence that builds a project incrementally

## Tooling Decision
Center the course on `uv` for practical workflow.

Rationale:
- It reflects current modern Python project management practice.
- It can cover dependency management, virtual environments, and project execution in one workflow.
- It still reinforces `pip` and `venv` concepts where those are useful for understanding the ecosystem.

## Structure Requirements
Each course should follow the shared repo format:
- `course.md` for overview and lesson order
- `lessons/<lesson-id>/lesson.md`
- `lessons/<lesson-id>/exercise.md`
- `lessons/<lesson-id>/answer.md`
- `catalog.md` as the root index

## Validation
Before considering the course complete:
- Confirm the course folder name is short, hyphenated, and unique
- Confirm every lesson has lesson, exercise, and answer files
- Confirm the catalog points to the new course folder
- Confirm exercise prompts are aligned with the lesson content

