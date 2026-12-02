package main

import (
	"log"
)

var road = "roygbv"

func part1(input string) int {
	dist := 0 // How far we've travelled so far.
	loc := 0  // Which letter of roygbv we're on.

	for _, next := range input {
		for i := range len(road) {
			pos := (loc + i + 1) % len(road)
			if road[pos] == byte(next) {
				dist += i + 1
				loc = pos
				break
			}
		}
	}
	return dist
}

func part2(input string) int {
	// Greedy algo: at each step, from the available waypoints,
	// pick the one that has the train travel the furthtest.

	// Convert the input waypoints into indices into the road string.
	program := make([]int, len(input))
	for i, waypoint := range input {
		switch waypoint {
		case 'r':
			program[i] = 0
		case 'o':
			program[i] = 1
		case 'y':
			program[i] = 2
		case 'g':
			program[i] = 3
		case 'b':
			program[i] = 4
		case 'v':
			program[i] = 5
		default:
			log.Fatal("oh no")
		}
	}

	// Keep track of which program inputs have been used so far.
	used := make([]bool, len(input))

	// Keep track of the current location as an index into the road string.
	loc := 0

	// Keep track of the distance travelled so far.
	distance := 0

	// For each step of the program, pick the waypoint that has the train travel the furthest.
	for range program {

		bestProgram := -1  // Best next program location so far.
		bestDistance := -1 // Best next distance so far.
		bestLoc := -1      // Best next location.

		for i := range program {
			if used[i] == true {
				continue // Skip used inputs.
			}

			// Best case: we're going from one letter to the same letter.
			if program[i] == loc {
				bestProgram = i
				bestDistance = 6
				bestLoc = loc
				break // Exit early, we cannot be this distance.
			}

			// Otherwise: keep track of the best distance we can achieve with the waypoints left.
			distance := (((program[i] - loc) % len(road)) + len(road)) % len(road)
			if distance > bestDistance {
				bestProgram = i
				bestDistance = distance
				bestLoc = program[i]
			}
		}

		used[bestProgram] = true
		distance += bestDistance
		loc = bestLoc
	}

	return distance
}
