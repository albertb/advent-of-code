package main

import (
	"image"
	"strings"
)

type Forest struct {
	trees  map[image.Point]struct{}
	bounds image.Rectangle
}

func parse(input string) Forest {
	var f Forest
	f.trees = map[image.Point]struct{}{}

	y := 0
	for line := range strings.SplitSeq(input, "\n") {
		x := 0
		for _, sym := range line {
			if sym == '#' {
				f.trees[image.Pt(x, y)] = struct{}{}
			}
			x++
			if x > f.bounds.Max.X {
				f.bounds.Max.X = x
			}
		}
		y++
		if y > f.bounds.Max.Y {
			f.bounds.Max.Y = y
		}

	}

	return f
}

func part1(input string) int {
	f := parse(input)
	squares := 0

	// For each row
	for y1 := range f.bounds.Max.Y {
		for x1 := range f.bounds.Max.X {
			// For each tree on that row
			if _, ok1 := f.trees[image.Pt(x1, y1)]; ok1 {
				for x2 := x1 + 1; x2 < f.bounds.Max.X; x2++ {
					// For each other tree on that row
					if _, ok2 := f.trees[image.Pt(x2, y1)]; ok2 {
						// Look for the other two trees that would make a square
						side := x2 - x1

						_, ok3 := f.trees[image.Pt(x1, y1+side)]
						_, ok4 := f.trees[image.Pt(x2, y1+side)]

						if ok3 && ok4 {
							squares++
						}
					}
				}
			}
		}
	}

	return squares
}

func part2(input string) int {
	f := parse(input)
	squares := 0

	for y1 := range f.bounds.Max.Y {
		for x1 := range f.bounds.Max.X {

			// For each tree
			if _, ok1 := f.trees[image.Pt(x1, y1)]; ok1 {
				for y2 := y1; y2 < f.bounds.Max.Y; y2++ {
					for x2 := x1 + 1; x2 < f.bounds.Max.X; x2++ {

						// For each other tree right and down
						if _, ok2 := f.trees[image.Pt(x2, y2)]; ok2 {

							// Look for the other two trees that would make a square
							dx, dy := x2-x1, y2-y1
							_, ok3 := f.trees[image.Pt(x1-dy, y1+dx)]
							_, ok4 := f.trees[image.Pt(x2-dy, y2+dx)]

							if ok3 && ok4 {
								squares++
							}
						}
					}
				}

			}
		}
	}

	return squares
}
