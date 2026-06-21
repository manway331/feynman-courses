# Errors and Testing

## Lesson
Go makes error handling explicit and testable.

Focus on:
- returning errors instead of panicking
- checking errors immediately
- writing table-driven tests
- using `go test` and `go test ./...`

The best Go code treats error paths as normal control flow, not as a surprise.

## Exercise
Complete `slugify.go` and `slugify_test.go` using test-driven development.

Requirements:
1. `Slugify` should trim whitespace.
2. It should lowercase the text.
3. It should replace spaces with hyphens.

## Answer
The tests should describe the desired behavior before the implementation is written.

Verification:
- `go test`
- both tests should pass

