package main

import (
	_ "embed"
	"testing"
)

//go:embed puzzle.txt
var puzzle string

func Test_part1(t *testing.T) {
	tests := []struct {
		name  string
		input string
		want  int
	}{
		{
			name:  "obbvb",
			input: "obbvb",
			want:  16,
		},
		{
			name:  "roygbv",
			input: "roygbv",
			want:  11,
		},
		{
			name:  "vbgyor",
			input: "vbgyor",
			want:  30,
		},
		{
			name:  "vvvvvv",
			input: "vvvvvv",
			want:  35,
		},
		{
			name:  "puzzle",
			input: puzzle,
			want:  3411,
		}}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := part1(tt.input); got != tt.want {
				t.Errorf("part1() = %v, want %v", got, tt.want)
			}
		})
	}
}
