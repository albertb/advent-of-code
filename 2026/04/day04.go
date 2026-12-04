package main

import (
	_ "embed"
	"fmt"
	"strings"
)

// countColors returns the number of colors in this barcode.
func countColors(barcode string) int {
	seen := [256]bool{}
	count := 0
	for i := range barcode {
		if barcode[i] != '?' && !seen[barcode[i]] {
			seen[barcode[i]] = true
			count++
		}
	}
	return count
}

// shortestPattern returns the shortest pattern that can print barcode.
func shortestPattern(barcode string) int {
	for n := max(countColors(barcode), 1); ; n++ {
		if prints(barcode, n) {
			return n
		}
	}
}

// prints returns whether a pattern of length n can print barcode.
func prints(barcode string, n int) bool {
	for start := range n {
		color := byte('?')
		for i := start; i < len(barcode); i += n {
			switch c := barcode[i]; {
			case c == '?':
				// Any color works here.
			case color == '?':
				// We need to use this color going forward.
				color = c
			case c != color:
				// This pattern CANNOT produce the barcode.
				return false
			}
		}
	}
	return true
}

func part1(input string) int {
	sum := 0
	for _, barcode := range strings.Fields(input) {
		sum += shortestPattern(barcode)
	}
	return sum
}

func part2(input string) int {
	return shortestPattern(strings.Join(strings.Fields(input), ""))
}

//go:embed puzzle.txt
var puzzle string

func main() {
	fmt.Println("Part 1:", part1(puzzle))
	fmt.Println("Part 2:", part2(puzzle))
}
