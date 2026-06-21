package main

import "testing"

func TestSlugifyTrimsWhitespace(t *testing.T) {
	got := Slugify("  Hello World  ")
	want := "hello-world"
	if got != want {
		t.Fatalf("got %q want %q", got, want)
	}
}

func TestSlugifyHandlesMultipleSpaces(t *testing.T) {
	got := Slugify("Go  Course")
	want := "go--course"
	if got != want {
		t.Fatalf("got %q want %q", got, want)
	}
}
