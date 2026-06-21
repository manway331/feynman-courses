# Packages, Imports, and Project Layout

## Lesson
Go scales by splitting code into packages with small responsibilities.

Focus on:
- package names
- import paths
- `main` packages vs library packages
- keeping reusable logic out of `main`

The goal is to keep executable code thin and reusable code easy to import.

## Exercise
Complete the two files so the formatting logic stays in a helper package and `main` still runs directly.

Requirements:
1. `formatter.go` should define `FormatName`.
2. `main.go` should call `FormatName`.
3. `main.go` should print the formatted name.

## Answer
The reusable formatting function belongs in `formatter.go`, and `main.go` should stay focused on execution.

Verification:
- `go run .`
- confirm the script prints the formatted name

