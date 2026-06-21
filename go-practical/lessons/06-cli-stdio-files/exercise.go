package main

import (
	"fmt"
	"io"
	"os"
	"strings"
)

func transformLine(line string) string {
	panic("implement transformLine")
}

func readLines(source string) ([]string, error) {
	if source == "" {
		data, err := io.ReadAll(os.Stdin)
		if err != nil {
			return nil, err
		}
		return strings.Split(strings.TrimRight(string(data), "\r\n"), "\n"), nil
	}

	data, err := os.ReadFile(source)
	if err != nil {
		return nil, err
	}
	return strings.Split(strings.TrimRight(string(data), "\r\n"), "\n"), nil
}

func main() {
	source := ""
	if len(os.Args) > 1 {
		source = os.Args[1]
	}
	lines, err := readLines(source)
	if err != nil {
		panic(err)
	}
	for _, line := range lines {
		fmt.Println(transformLine(line))
	}
}
