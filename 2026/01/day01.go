package main

import (
	"log"
	"maps"
	"slices"
	"strconv"
	"strings"
)

func parse(input string) []int {
	var ids []int

	for raw := range strings.Lines(input) {
		line := strings.TrimRight(raw, "\n")
		if i, err := strconv.Atoi(line); err != nil {
			log.Fatal(err)
		} else {
			ids = append(ids, i)
		}
	}
	return ids
}

func part1(input string) int {
	ids := parse(input)

	counts := map[int]int{}
	for _, id := range ids {
		counts[id] += 1
	}
	if len(counts) < 3 {
		return 0
	}

	// Sort the map values in decreasing count order.
	sorted := slices.SortedFunc(maps.Keys(counts), func(a, b int) int {
		return counts[b] - counts[a]
	})

	return sorted[0] * sorted[1] * sorted[2]
}
