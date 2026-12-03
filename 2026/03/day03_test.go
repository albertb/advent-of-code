package main

import (
	_ "embed"
	"fmt"
	"testing"
)

//go:embed puzzle.txt
var puzzle string

func Test_part1(t *testing.T) {
	type testCase struct {
		name  string
		input string
		want  int
	}

	var ones = []string{
		`
#...#
.....
.....
.....
#...#`,
		`
.#..#
.....
.....
.#..#`,
		`
.....
.....
.....
.##..
.##..
.....`,
		`
#.###
.##.#
##.##
.#.#.
.##.#`,
	}

	var twos = []string{
		`
#..#
.##.
.##.
#..#`,
		`
#...#
.....
..#.#
.....
#.#.#`,
		`
#...#..
.......
..#...#
.......
#...#..
.......
..#...#`,
		`
.##..
.##.#
.....
#.##.
..##.`,
	}

	tests := []testCase{}

	for i, one := range ones {
		tests = append(tests, testCase{
			name:  fmt.Sprint("one #", i),
			input: one,
			want:  1})
	}
	for i, two := range twos {
		tests = append(tests, testCase{
			name:  fmt.Sprint("two #", i),
			input: two,
			want:  2})
	}
	tests = append(tests, []testCase{
		{
			name: "five",
			input: `#.#.#
.....
#.#.#
.....
#.#.#`,
			want: 5,
		},
		{
			name: "thitry",
			input: `#####
#####
#####
#####
#####`,
			want: 30,
		}, {
			name:  "puzzle",
			input: puzzle,
			want:  290,
		}}...)

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := part1(tt.input); got != tt.want {
				t.Errorf("part1() = %v, want %v", got, tt.want)
			}
		})
	}
}

func Test_part2(t *testing.T) {
	var ones = []string{
		`
#...#
.....
.....
.....
#...#`,
		`
.#...
....#
.....
#....
...#.`,
		`
..#..
.....
#...#
.....
..#..`,
		`
....#..
.......
#......
.......
......#
.......
..#....`,
	}

	var sixes = []string{
		`
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#`,
		`
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..`,
	}

	var fives = []string{
		`
#.###
.##.#
##.##
.#.#.
.##.#`,
	}

	var oneninesix = []string{
		`
#######
#######
#######
#######
#######
#######
#######`,
	}

	groups := []struct {
		name   string
		inputs []string
		want   int
	}{
		{"one", ones, 1},
		{"six", sixes, 6},
		{"five", fives, 5},
		{"196", oneninesix, 196},
		{"puzzle", []string{puzzle}, 1115},
	}

	for _, g := range groups {
		for i, input := range g.inputs {
			name := g.name
			if len(g.inputs) > 1 {
				name = fmt.Sprintf("%s/%d", g.name, i)
			}
			t.Run(name, func(t *testing.T) {
				if got := part2(input); got != g.want {
					t.Errorf("part2() = %d, want %d", got, g.want)
				}
			})
		}
	}
}
