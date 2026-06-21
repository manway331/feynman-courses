package main

import "fmt"

type Summary struct {
	Count   int
	Min     int
	Max     int
	Average float64
}

func analyze(values []int) Summary {
	panic("implement analyze")
}

func main() {
	fmt.Println(analyze([]int{3, 7, 10}))
}
