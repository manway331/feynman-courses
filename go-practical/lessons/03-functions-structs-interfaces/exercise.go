package main

import "fmt"

type Printer interface {
	Print() string
}

type Greeter struct {
	Name string
}

func (g Greeter) Print() string {
	panic("implement Print")
}

func main() {
	var p Printer = Greeter{Name: "Go"}
	fmt.Println(p.Print())
}
