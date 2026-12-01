package main

import (
	"log"
	"maps"
	"slices"
	"strconv"
	"strings"
)

func parse(input string) map[int]int {
	counts := map[int]int{}

	for raw := range strings.Lines(input) {
		line := strings.TrimRight(raw, "\n")
		if i, err := strconv.Atoi(line); err != nil {
			log.Fatal(err)
		} else {
			counts[i] += 1
		}
	}
	return counts
}

func part1(input string) int {
	counts := parse(input)

	// Sort the map values in decreasing count order.
	sorted := slices.SortedFunc(maps.Keys(counts), func(a, b int) int {
		return counts[b] - counts[a]
	})

	return sorted[0] * sorted[1] * sorted[2]
}

func part2(input string) int {
	counts := parse(input)

	// Sort the map values in increasing count order.
	sorted := slices.SortedFunc(maps.Keys(counts), func(a, b int) int {
		return counts[a] - counts[b]
	})

	return sorted[0] * sorted[1] * sorted[2]
}
