# Go Practical Course Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Create an intermediate Go course for experienced programmers that teaches idiomatic Go, testing, CLI/file handling, and concurrency through concrete coding exercises.

**Architecture:** The course will live in a new course folder with one lesson folder per topic. Each lesson will have separate `lesson.md`, `exercise.md`, and `answer.md` files. Exercises will be code-first Go tasks with starter `.go` files and, where useful, test files so the learner can verify behavior with the Go toolchain.

**Tech Stack:** Markdown course files, Go standard library, Go modules, `go test`, `go run`.

---

### Task 1: Add the course index and overview

**Files:**
- Modify: `catalog.md`
- Create: `go-practical/course.md`

- [ ] **Step 1: Update the catalog**

```md
# Catalog

- python-practical -> python-practical
- go-practical -> go-practical
```

- [ ] **Step 2: Write the course overview**

```md
# Go Practical

## Overview
This course teaches practical Go for experienced programmers. It covers modules, syntax, structs, interfaces, errors, tests, CLI work, and concurrency through hands-on exercises.

## Lessons
1. lessons/01-setup-modules
2. lessons/02-core-syntax-types
3. lessons/03-functions-structs-interfaces
4. lessons/04-packages-imports-layout
5. lessons/05-errors-testing
6. lessons/06-cli-stdio-files
7. lessons/07-concurrency-context
8. lessons/08-capstone
```

- [ ] **Step 3: Verify the files exist**

Run:
```powershell
Get-ChildItem catalog.md, go-practical\course.md
```
Expected: both files are listed.

- [ ] **Step 4: Commit**

```powershell
git add catalog.md go-practical/course.md
git commit -m "Add Go practical course index"
```

### Task 2: Scaffold the lesson folders

**Files:**
- Create: `go-practical/lessons/01-setup-modules/lesson.md`
- Create: `go-practical/lessons/01-setup-modules/exercise.md`
- Create: `go-practical/lessons/01-setup-modules/answer.md`
- Create: `go-practical/lessons/01-setup-modules/exercise.go`
- Create: `go-practical/lessons/02-core-syntax-types/lesson.md`
- Create: `go-practical/lessons/02-core-syntax-types/exercise.md`
- Create: `go-practical/lessons/02-core-syntax-types/answer.md`
- Create: `go-practical/lessons/02-core-syntax-types/exercise.go`
- Create: `go-practical/lessons/03-functions-structs-interfaces/lesson.md`
- Create: `go-practical/lessons/03-functions-structs-interfaces/exercise.md`
- Create: `go-practical/lessons/03-functions-structs-interfaces/answer.md`
- Create: `go-practical/lessons/03-functions-structs-interfaces/exercise.go`
- Create: `go-practical/lessons/04-packages-imports-layout/lesson.md`
- Create: `go-practical/lessons/04-packages-imports-layout/exercise.md`
- Create: `go-practical/lessons/04-packages-imports-layout/answer.md`
- Create: `go-practical/lessons/04-packages-imports-layout/main.go`
- Create: `go-practical/lessons/04-packages-imports-layout/formatter.go`
- Create: `go-practical/lessons/05-errors-testing/lesson.md`
- Create: `go-practical/lessons/05-errors-testing/exercise.md`
- Create: `go-practical/lessons/05-errors-testing/answer.md`
- Create: `go-practical/lessons/05-errors-testing/slugify.go`
- Create: `go-practical/lessons/05-errors-testing/slugify_test.go`
- Create: `go-practical/lessons/06-cli-stdio-files/lesson.md`
- Create: `go-practical/lessons/06-cli-stdio-files/exercise.md`
- Create: `go-practical/lessons/06-cli-stdio-files/answer.md`
- Create: `go-practical/lessons/06-cli-stdio-files/exercise.go`
- Create: `go-practical/lessons/07-concurrency-context/lesson.md`
- Create: `go-practical/lessons/07-concurrency-context/exercise.md`
- Create: `go-practical/lessons/07-concurrency-context/answer.md`
- Create: `go-practical/lessons/07-concurrency-context/exercise.go`
- Create: `go-practical/lessons/08-capstone/lesson.md`
- Create: `go-practical/lessons/08-capstone/exercise.md`
- Create: `go-practical/lessons/08-capstone/answer.md`
- Create: `go-practical/lessons/08-capstone/exercise.go`

- [ ] **Step 1: Create the folder tree**

Use the shared format with one lesson folder per topic and separate lesson, exercise, and answer files.

- [ ] **Step 2: Verify the lesson folders exist**

Run:
```powershell
Get-ChildItem go-practical\lessons -Directory
```
Expected: eight lesson directories.

- [ ] **Step 3: Commit**

```powershell
git add go-practical/lessons
git commit -m "Scaffold Go practical lessons"
```

### Task 3: Write lesson content and exercises

**Files:**
- Modify: `go-practical/lessons/*/lesson.md`
- Modify: `go-practical/lessons/*/exercise.md`
- Modify: `go-practical/lessons/*/answer.md`
- Modify: `go-practical/lessons/*/*.go`

- [ ] **Step 1: Fill in lesson content**

Use the lesson sequence from the plan:
- Go setup and modules
- core syntax and types
- functions, structs, and interfaces
- packages, imports, and layout
- errors and testing
- CLI, stdin/stdout, and files
- concurrency with goroutines, channels, and `context`
- capstone

- [ ] **Step 2: Add concrete exercises**

Each exercise should require the learner to change Go code, not just answer questions.

Examples:
- implement a small formatter
- complete a struct and method
- fix a package import boundary
- write tests for `slugify`
- process stdin or files
- coordinate goroutines with cancellation

- [ ] **Step 3: Add answer guidance**

Each answer file should describe the expected solution shape and the verification command, without dumping a full unrelated implementation.

- [ ] **Step 4: Commit**

```powershell
git add go-practical/lessons
git commit -m "Add Go practical lesson content"
```

### Task 4: Review the course for coverage and consistency

**Files:**
- Review: `catalog.md`
- Review: `go-practical/course.md`
- Review: `go-practical/lessons/*`

- [ ] **Step 1: Check coverage against the design**

Confirm the course includes:
- modules
- syntax and types
- structs and interfaces
- packages and imports
- testing
- CLI/file work
- concurrency
- capstone

- [ ] **Step 2: Check naming consistency**

Confirm the folder name stays short and hyphenated and that the lesson order in `course.md` matches the folder structure.

- [ ] **Step 3: Commit the final state**

```powershell
git add catalog.md go-practical
git commit -m "Complete Go practical course"
```

