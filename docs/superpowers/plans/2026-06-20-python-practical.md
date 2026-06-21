# Python Practical Course Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Create a deeper Python course for experienced programmers that teaches syntax, imports, packaging with `uv`, async, stdio, and TDD practice through exercises.

**Architecture:** The course will live as one course folder in the repo, with one lesson folder per topic. Each lesson will have separate `lesson.md`, `exercise.md`, and `answer.md` files so teaching content and practice can evolve independently. The root `catalog.md` will point to the new course folder.

**Tech Stack:** Markdown course files, `uv`-centered Python workflow, `pip`/`venv` as supporting ecosystem concepts.

---

### Task 1: Add the course index and overview

**Files:**
- Create: `catalog.md`
- Create: `python-practical/course.md`

- [ ] **Step 1: Write the course index**

```md
# Catalog

- python-practical -> python-practical
```

- [ ] **Step 2: Write the course overview**

```md
# Python Practical

## Overview
This course teaches practical Python for experienced programmers. It covers core syntax, imports, packaging with `uv`, stdio, async, and repeated TDD practice through exercises.

## Lessons
1. lessons/01-orientation-uv
2. lessons/02-core-syntax
3. lessons/03-control-flow-functions-errors
4. lessons/04-modules-imports-layout
5. lessons/05-stdio-files-cli
6. lessons/06-packaging-uv-pip-venv
7. lessons/07-testing-tdd
8. lessons/08-async-await
9. lessons/09-capstone
```

- [ ] **Step 3: Verify the files exist**

Run:
```powershell
Get-ChildItem catalog.md, python-practical\course.md
```
Expected: both files are listed.

- [ ] **Step 4: Commit**

```powershell
git add catalog.md python-practical/course.md
git commit -m "Add Python practical course index"
```

### Task 2: Scaffold the course lesson folders

**Files:**
- Create: `python-practical/lessons/01-orientation-uv/lesson.md`
- Create: `python-practical/lessons/01-orientation-uv/exercise.md`
- Create: `python-practical/lessons/01-orientation-uv/answer.md`
- Create: `python-practical/lessons/02-core-syntax/lesson.md`
- Create: `python-practical/lessons/02-core-syntax/exercise.md`
- Create: `python-practical/lessons/02-core-syntax/answer.md`
- Create: `python-practical/lessons/03-control-flow-functions-errors/lesson.md`
- Create: `python-practical/lessons/03-control-flow-functions-errors/exercise.md`
- Create: `python-practical/lessons/03-control-flow-functions-errors/answer.md`
- Create: `python-practical/lessons/04-modules-imports-layout/lesson.md`
- Create: `python-practical/lessons/04-modules-imports-layout/exercise.md`
- Create: `python-practical/lessons/04-modules-imports-layout/answer.md`
- Create: `python-practical/lessons/05-stdio-files-cli/lesson.md`
- Create: `python-practical/lessons/05-stdio-files-cli/exercise.md`
- Create: `python-practical/lessons/05-stdio-files-cli/answer.md`
- Create: `python-practical/lessons/06-packaging-uv-pip-venv/lesson.md`
- Create: `python-practical/lessons/06-packaging-uv-pip-venv/exercise.md`
- Create: `python-practical/lessons/06-packaging-uv-pip-venv/answer.md`
- Create: `python-practical/lessons/07-testing-tdd/lesson.md`
- Create: `python-practical/lessons/07-testing-tdd/exercise.md`
- Create: `python-practical/lessons/07-testing-tdd/answer.md`
- Create: `python-practical/lessons/08-async-await/lesson.md`
- Create: `python-practical/lessons/08-async-await/exercise.md`
- Create: `python-practical/lessons/08-async-await/answer.md`
- Create: `python-practical/lessons/09-capstone/lesson.md`
- Create: `python-practical/lessons/09-capstone/exercise.md`
- Create: `python-practical/lessons/09-capstone/answer.md`

- [ ] **Step 1: Create the folder tree**

Use the lesson template structure from the shared course template:
```md
# Lesson Title

## Lesson
Write the lesson content here.

## Exercise
Write the practice prompt here.

## Answer
Write the expected answer or verification guidance here.
```

- [ ] **Step 2: Verify the lesson folders exist**

Run:
```powershell
Get-ChildItem python-practical\lessons -Directory
```
Expected: nine lesson directories.

- [ ] **Step 3: Commit**

```powershell
git add python-practical/lessons
git commit -m "Scaffold Python practical lessons"
```

### Task 3: Write lesson content and exercises

**Files:**
- Modify: `python-practical/lessons/*/lesson.md`
- Modify: `python-practical/lessons/*/exercise.md`
- Modify: `python-practical/lessons/*/answer.md`

- [ ] **Step 1: Fill in the lesson series**

Use concrete content aligned to each lesson:
- Lesson 1: install/use `uv`, run scripts, understand the project workflow
- Lesson 2: values, types, strings, lists, dicts, tuples, sets
- Lesson 3: if/for/while, functions, exceptions, return values
- Lesson 4: modules, imports, `__name__ == "__main__"`, project layout
- Lesson 5: stdin/stdout, file IO, simple CLI patterns
- Lesson 6: `uv init`, dependencies, lockfiles, `pip` and `venv` basics
- Lesson 7: testing basics, `pytest`, TDD loops, red-green-refactor
- Lesson 8: `async def`, `await`, task gathering, cancellation basics
- Lesson 9: capstone that uses tests first and packages code cleanly

- [ ] **Step 2: Add exercises**

Each exercise should be small and specific:
- one syntax rewrite exercise
- one import/module exercise
- one CLI or stdio exercise
- one packaging exercise
- one TDD exercise
- one async exercise
- one capstone build-up exercise

- [ ] **Step 3: Add answer guidance**

Each answer file should explain the expected solution shape and include enough detail to verify correctness without turning into a full solution dump.

- [ ] **Step 4: Commit**

```powershell
git add python-practical/lessons
git commit -m "Add Python practical lesson content"
```

### Task 4: Review the course for coverage and consistency

**Files:**
- Review: `catalog.md`
- Review: `python-practical/course.md`
- Review: `python-practical/lessons/*`

- [ ] **Step 1: Check coverage against the design**

Confirm the course includes:
- syntax
- imports
- `uv`
- stdio
- async
- TDD exercises

- [ ] **Step 2: Check naming consistency**

Confirm the folder name stays short and hyphenated and that the lesson order in `course.md` matches the folders on disk.

- [ ] **Step 3: Commit the final state**

```powershell
git add catalog.md python-practical
git commit -m "Complete Python practical course"
```

