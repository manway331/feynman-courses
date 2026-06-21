# Concurrency with Goroutines, Channels, and `context`

Complete `exercise.go` so it runs two tasks concurrently and respects cancellation.

Requirements:
1. Each worker should wait for a different duration.
2. Each worker should send a string result.
3. Cancellation should stop waiting work.

