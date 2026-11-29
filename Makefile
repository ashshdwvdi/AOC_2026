PYTHON ?= python3
DAY ?=
LANG ?=

.PHONY: help day setup run clean

help:
	@echo "make day DAY=1 LANG=py       Create one two-part solution (days 1-12)"
	@echo "make setup                    Create all 12 two-part solutions"
	@echo "make run DAY=1 LANG=py        Run both parts of one solution"
	@echo "make clean                    Remove generated solutions (keeps inputs)"

day:
	@test -n "$(DAY)" || (echo "DAY is required"; exit 1)
	@test -n "$(LANG)" || (echo "LANG is required: py, go, or swift"; exit 1)
	@$(PYTHON) utils/new_day.py "$(DAY)" "$(LANG)"

setup:
	@for day in 1 2 3 4; do $(PYTHON) utils/new_day.py $$day py; done
	@for day in 5 6 7 8; do $(PYTHON) utils/new_day.py $$day go; done
	@for day in 9 10 11 12; do $(PYTHON) utils/new_day.py $$day swift; done

run:
	@test -n "$(DAY)" || (echo "DAY is required"; exit 1)
	@test -n "$(LANG)" || (echo "LANG is required: py, go, or swift"; exit 1)
	@if [ "$(LANG)" = "py" ]; then \
		$(PYTHON) -m "solns.Day_$(DAY)_py"; \
	elif [ "$(LANG)" = "go" ]; then \
		go run "./solns/Day_$(DAY)_go"; \
	elif [ "$(LANG)" = "swift" ]; then \
		swiftc utils/swift_aoc.swift "solns/Day_$(DAY)_swift.swift" -o "/tmp/aoc_2026_day_$(DAY)" && "/tmp/aoc_2026_day_$(DAY)"; \
	else \
		echo "LANG must be py, go, or swift"; exit 1; \
	fi

clean:
	@find solns -type f \( -name 'Day_*_py.py' -o -name 'Day_*_go.go' -o -name 'Day_*_swift.swift' \) -delete
	@find solns -type d -empty -delete
