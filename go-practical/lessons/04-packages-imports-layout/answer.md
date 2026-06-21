# Packages, Imports, and Project Layout

The formatting helper should live outside `main` logic, and `main.go` should just call it.

One valid implementation is:
```go
func FormatName(name string) string {
	return "Hello, " + name
}
```

Verification:
- `go run .`
- confirm the output uses the formatting helper

