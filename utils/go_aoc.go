package utils

import (
	"bufio"
	"fmt"
	"os"
	"path/filepath"
)

// InputPath returns the conventional input path for a day.
func InputPath(day int) string {
	return filepath.Join("inputs", fmt.Sprintf("Day_%d.txt", day))
}

// ReadLines reads a day's input without retaining newline characters.
func ReadLines(day int) ([]string, error) {
	file, err := os.Open(InputPath(day))
	if err != nil {
		return nil, err
	}
	defer file.Close()

	var lines []string
	scanner := bufio.NewScanner(file)
	for scanner.Scan() {
		lines = append(lines, scanner.Text())
	}
	if err := scanner.Err(); err != nil {
		return nil, err
	}
	return lines, nil
}
