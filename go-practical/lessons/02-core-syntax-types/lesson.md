# Core Syntax and Types

## Lesson
Go has a small syntax surface, but the type system matters.

Focus on:
- variables and short declarations
- strings, integers, booleans, slices, maps, and structs
- zero values
- `if`, `for`, and `switch`

Prefer explicitness over cleverness. Most Go code is readable because it keeps control flow and data shapes simple.

## Exercise
Complete `exercise.go` so it analyzes a slice of integers and returns a summary.

Requirements:
1. Return a `Summary` struct with `Count`, `Min`, `Max`, and `Average`.
2. Round the average to two decimal places.
3. Print the summary for `[]int{3, 7, 10}`.

## Answer
The implementation should use a struct for the result and compute the statistics from the input slice.

Verification:
- `go run exercise.go`
- confirm the printed summary matches the expected values

