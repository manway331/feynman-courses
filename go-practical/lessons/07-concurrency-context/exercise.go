package main

import (
	"context"
	"fmt"
	"time"
)

func worker(ctx context.Context, delay time.Duration, label string, out chan<- string) {
	panic("implement worker")
}

func main() {
	ctx, cancel := context.WithTimeout(context.Background(), time.Second)
	defer cancel()

	out := make(chan string, 2)
	go worker(ctx, 100*time.Millisecond, "first", out)
	go worker(ctx, 200*time.Millisecond, "second", out)

	fmt.Println(<-out)
	fmt.Println(<-out)
}
