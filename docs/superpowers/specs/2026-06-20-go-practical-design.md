# Go Practical Course Design

## Goal
Create a deeper Go course for an experienced programmer who wants idiomatic, production-oriented Go. The course should cover core language features, packages, testing, CLI/file handling, and concurrency with practical exercises.

## Audience
- Learners who already know programming basics in another language
- Learners who want to write maintainable Go for real projects
- Learners who want a course that goes beyond syntax into modules, testing, and concurrency

## Scope
Include:
- Go module setup and project workflow
- Core syntax, types, control flow, and zero values
- Functions, methods, structs, and interfaces
- Packages, imports, and project layout
- Error handling and testing
- CLI, stdin/stdout, and file handling
- Concurrency with goroutines, channels, and `context`
- A capstone project that combines the above

Exclude:
- Web frameworks
- Database drivers and ORMs
- Advanced generics beyond what is needed for idiomatic day-to-day code
- Deep runtime internals

## Course Shape
Use a multi-module structure so the learner can build Go knowledge in layers.

Proposed lesson order:
1. Go setup and modules
2. Core syntax and types
3. Functions, methods, structs, and interfaces
4. Packages, imports, and project layout
5. Errors and testing
6. CLI, stdin/stdout, and files
7. Concurrency with goroutines, channels, and `context`
8. Capstone project

## Exercise Model
Use code-first exercises. Each lesson should include a concrete programming task with starter Go code and a verification path.

Exercise types:
- Small implementation tasks for syntax and language features
- TDD tasks where tests drive the implementation
- CLI/file-processing tasks with runnable commands
- Concurrency tasks with explicit expected behavior
- Capstone tasks that combine package boundaries and tests

## Tooling Decision
Center the course on the standard Go toolchain and modules.

Rationale:
- `go mod`, `go test`, and `go run` are the default Go workflow
- Standard library-first examples keep the course broadly useful
- The course should teach idiomatic Go habits rather than framework-specific patterns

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
- Confirm exercises are concrete programming tasks with verifiable outcomes

