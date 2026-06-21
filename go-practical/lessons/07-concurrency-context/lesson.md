# Concurrency with Goroutines, Channels, and `context`

## Lesson
Concurrency is one of Go’s strongest practical features.

Focus on:
- goroutines
- channels
- `select`
- cancellation with `context`
- coordinating work without shared mutable state when possible

The goal is to manage concurrent work clearly, not to add concurrency everywhere.

## Exercise
Complete `exercise.go` so it runs two tasks concurrently and respects cancellation.

Requirements:
1. Each worker should wait for a different duration.
2. Each worker should send a string result.
3. Cancellation should stop waiting work.

## Answer
A correct solution uses goroutines and channels, and it should not block forever if the context is canceled.

Verification:
- `go run exercise.go`
- confirm both task results are printed

