package main

import "testing"

func Test_part1(t *testing.T) {
	tests := []struct {
		input string
		want  int
	}{
		{input: "rgbrgbrgbr", want: 3},
		{input: "?rv", want: 2},
		{input: "o??v???y", want: 5},
		{input: "??bg?v??", want: 4},
		{input: "??b?????", want: 1},
		{input: "???", want: 1},
		{input: `rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???`, want: 16},
	}
	for _, tt := range tests {
		t.Run(tt.input, func(t *testing.T) {
			if got := part1(tt.input); got != tt.want {
				t.Errorf("part1() = %v, want %v", got, tt.want)
			}
		})
	}
}

func Test_part2(t *testing.T) {
	tests := []struct {
		input string
		want  int
	}{
		{input: `
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r`,
			want: 16,
		},
	}
	for _, tt := range tests {
		t.Run(tt.input, func(t *testing.T) {
			if got := part2(tt.input); got != tt.want {
				t.Errorf("part2() = %v, want %v", got, tt.want)
			}
		})
	}
}
