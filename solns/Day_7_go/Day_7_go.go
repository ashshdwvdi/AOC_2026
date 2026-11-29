package main

import (
	"fmt"
	"log"

	"aoc2026/utils"
)

const day = 7

func solve(lines []string) (any, any) {
	var part1 any
	var part2 any
	return part1, part2
}

func main() {
	lines, err := utils.ReadLines(day)
	if err != nil {
		log.Fatal(err)
	}
	part1, part2 := solve(lines)
	fmt.Printf("Part 1: %v\n", part1)
	fmt.Printf("Part 2: %v\n", part2)
}
