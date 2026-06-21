# CLI, Stdio, and Files

The transformation should be a small pure function such as:
```go
func transformLine(line string) string {
	return strings.ToUpper(line)
}
```

Verification:
- `go run exercise.go`
- `go run exercise.go input.txt`
- confirm the lines are uppercased in both cases

