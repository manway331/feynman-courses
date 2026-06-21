# Go Setup and Modules

A correct solution keeps the formatting logic in `moduleMessage` and prints the result from `main()`.

One valid implementation is:
```go
func moduleMessage(name string) string {
	return "Hello from " + name
}
```

Verification:
- `go run exercise.go`
- confirm the output includes `Go`

