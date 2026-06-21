# Errors and Testing

The tests should describe the behavior first, and the implementation should make them pass.

One valid implementation is:
```go
func Slugify(text string) string {
	return strings.ReplaceAll(strings.ToLower(strings.TrimSpace(text)), " ", "-")
}
```

Verification:
- `go test`
- both tests should pass

