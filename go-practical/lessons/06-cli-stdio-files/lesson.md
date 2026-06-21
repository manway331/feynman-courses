# CLI, Stdio, and Files

## Lesson
Go is often used for command-line tools and file processing.

Focus on:
- `os.Args`
- `os.Stdin` and `os.Stdout`
- reading files with `os.ReadFile`
- keeping transformation logic separate from IO

Thin CLI wrappers are easier to test and reuse.

## Exercise
Complete `exercise.go` so it reads text from stdin or a file and prints uppercase output.

Requirements:
1. If no filename is passed, read from stdin.
2. If a filename is passed, read that file.
3. Transform each line to uppercase before printing.

## Answer
The pure transformation should be separate from the input selection and printing logic.

Verification:
- `go run exercise.go`
- `go run exercise.go input.txt`
- confirm both code paths uppercase the lines

