# Functions, Structs, and Interfaces

## Lesson
Functions are the unit of behavior in Go, and structs are the usual unit of state.

Focus on:
- function signatures
- methods on structs
- pointer receivers vs value receivers
- interfaces as behavior boundaries

Use interfaces only when they clarify dependencies. In Go, small interfaces are preferred because they make code easier to test and compose.

## Exercise
Complete `exercise.go` so a `Greeter` type satisfies a `Printer` interface.

Requirements:
1. `Greeter` should store a `Name`.
2. `Greeter` should implement `Print() string`.
3. `main()` should print the greeting.

## Answer
A correct solution defines a small struct and gives it a method that matches the interface.

Verification:
- `go run exercise.go`
- confirm the greeting is printed

