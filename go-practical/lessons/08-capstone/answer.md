# Capstone

A strong answer separates the transformation from file and CLI handling and verifies the pure logic with tests.

One valid normalization strategy is:
```go
func normalizeText(text string) string {
	return strings.ToLower(strings.Join(strings.Fields(text), " "))
}
```

Verification:
- `go test`
- `go run .`
- confirm the normalized output is stable

