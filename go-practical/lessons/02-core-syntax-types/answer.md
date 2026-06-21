# Core Syntax and Types

The implementation should use a struct for the result and compute the statistics from the input slice.

One valid `analyze` implementation computes:
- `Count` with `len(values)`
- `Min` and `Max` by scanning the slice
- `Average` with `float64(sum) / float64(len(values))`

Verification:
- `go run exercise.go`
- confirm the printed summary matches the expected values

