# Concurrency with Goroutines, Channels, and `context`

A correct solution has `worker` wait with `time.After` or `time.NewTimer`, then send a result unless the context is canceled.

Verification:
- `go run exercise.go`
- confirm both task results are printed

