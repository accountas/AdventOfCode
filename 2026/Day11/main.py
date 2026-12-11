import sys
from dataclasses import dataclass

from common.data import get_data
from common.grid import *
from common.utils import time_it


@dataclass
class Instruction:
    add: int
    mul: int
    condition: tuple[str, int] | None

    def apply(self, value):
        if self.condition_true(value):
            value *= self.mul
            value += self.add
        return value

    def solve_for_range(self, start, end):
        reverse_start, reverse_end = sorted(
            [(start - self.add) * self.mul, (end - self.add) * self.mul]
        )

        if not self.condition:
            return [[reverse_start, reverse_end]]

        solutions = []

        if self.condition[0] == "<":
            solutions.append([max(start, self.condition[1]), end])
            solutions.append([reverse_start, min(reverse_end, self.condition[1] - 1)])
        else:
            solutions.append([start, min(end, self.condition[1])])
            solutions.append([max(reverse_start, self.condition[1] + 1), reverse_end])

        solutions = [r for r in solutions if r[0] <= r[1]]
        return solutions

    def condition_true(self, value):
        return not self.condition or eval(
            f"{value} {self.condition[0]}  {self.condition[1]}"
        )


def merge_ranges(ranges: list[list[int]]) -> list[list[int]]:
    sorted_ranges = sorted(ranges, key=lambda x: x[0])
    merged = [list(sorted_ranges[0])]

    for start, end in sorted_ranges[1:]:
        last_end = merged[-1][1]
        if start <= last_end + 1:
            merged[-1][1] = max(last_end, end)
        else:
            merged.append([start, end])

    return merged


def parse_input(raw_input):
    instructions = []
    for line in raw_input.splitlines():
        if line.startswith("--"):
            break
        tokens = line.split()
        if tokens[3] == "+":
            add = int(tokens[4])
            mul = 1
        else:
            add = int(tokens[2])
            mul = -1

        if len(tokens) > 5:
            condition = (tokens[-2], int(tokens[-1]))
        else:
            condition = None
        instructions.append(Instruction(add, mul, condition))
    return instructions


def main():
    raw_input = get_data(year=2026, day=11, sample="-s" in sys.argv).strip()
    instructions = parse_input(raw_input)

    acc = 2026
    for ins in instructions:
        acc = ins.apply(acc)
    print("Part 1:", acc)

    valid_ranges = [(2026, 2026)]
    for ins in instructions[::-1]:
        new_ranges = []
        for start, end in valid_ranges:
            new_ranges += ins.solve_for_range(start, end)
        valid_ranges = merge_ranges(new_ranges)

    print("Part 2:", sum(r[1] - r[0] + 1 for r in valid_ranges))


if __name__ == "__main__":
    time_it(main)
