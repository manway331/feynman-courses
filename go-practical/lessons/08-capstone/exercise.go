package main

import (
	"fmt"
	"os"
)

func normalizeText(text string) string {
	panic("implement normalizeText")
}

func readText(source string) (string, error) {
	panic("implement readText")
}

func main() {
	source := ""
	if len(os.Args) > 1 {
		source = os.Args[1]
	}

	text, err := readText(source)
	if err != nil {
		panic(err)
	}
	fmt.Println(normalizeText(text))
}
