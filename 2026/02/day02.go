package main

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
