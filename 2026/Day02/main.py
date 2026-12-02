import sys
from collections import Counter

from common.data import get_data

WAYPOINTS = "roygbv"


def number_of_steps(current_colour, next_colour):
    now = WAYPOINTS.index(current_colour)
    next = WAYPOINTS.index(next_colour)
    return (next - now) % 6 if now != next else 6


def part_1(program):
    position = 0
    for op in program:
        position += number_of_steps(WAYPOINTS[position % 6], op)
    return position


def part_2(program):
    counts = Counter(program)
    position = 0
    for _ in program:
        best_move = max(
            (number_of_steps(WAYPOINTS[position % 6], next), next)
            for next in WAYPOINTS
            if counts.get(next, 0) > 0
        )
        position += best_move[0]
        counts.subtract(best_move[1])
    return position


def main():
    program = get_data(year=2026, day=2, sample="-s" in sys.argv).strip()

    print("Part 1:", part_1(program))
    print("Part 2:", part_2(program))


if __name__ == "__main__":
    main()
