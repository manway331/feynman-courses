# Go Setup and Modules

## Lesson
Go projects start with modules. A module gives your code a stable import path and a repeatable toolchain workflow.

Focus on:
- `go mod init`
- `go run`
- `go test`
- `go test ./...`

The point of modules is to make dependencies and imports predictable. Keep project code inside a module instead of relying on loose files in arbitrary directories.

## Exercise
Complete `exercise.go` so it prints a short module status message.

Requirements:
1. `moduleMessage(name string)` should return a string.
2. `main()` should print the message for `Go`.
3. Keep the file runnable with `go run exercise.go`.

## Answer
A correct solution keeps the formatting logic in `moduleMessage` and prints the result from `main()`.

Verification:
- `go run exercise.go`
- confirm the output includes `Go`

