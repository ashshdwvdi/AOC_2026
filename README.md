# Advent of Code 2026

This project contains 12 days, with Part 1 and Part 2 for each day. Solutions
are split evenly across three languages:

- Days 1–4: Python
- Days 5–8: Go
- Days 9–12: Swift

Create all twelve two-part starter files:

```sh
make setup
```

Create or run one day (valid days are 1–12):

```sh
make day DAY=3 LANG=py
make run DAY=3 LANG=py
```

Inputs use `inputs/Day_<day>.txt`; solutions use
`solns/Day_<day>_<language>.<extension>`. Go solutions live in a matching
per-day directory, for example `solns/Day_5_go/Day_5_go.go`, because each Go
executable requires its own package directory. Existing solution files are
never overwritten by the generator.
