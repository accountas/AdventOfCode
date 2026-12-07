import re
import sys

import z3

from common.data import get_data
from common.point import Point
from common.utils import time_it


def main():
    raw_input = get_data(year=2026, day=7, sample="-s" in sys.argv).strip()

    vars = {}
    solver = z3.Solver()

    def get_var(node):
        if node not in vars:
            vars[node] = Point(z3.Real(f"{node}.x"), z3.Real(f"{node}.y"))
        return vars[node]

    for line in raw_input.splitlines():
        exact = re.fullmatch(r"(.+?) is at (-?\d+),(-?\d+)", line)
        offset = re.fullmatch(r"(.+?) is ([+-]?\d+),([+-]?\d+) from (.+)", line)
        between = re.fullmatch(r"(.+?) is between (.+?) and (.+)", line)

        if exact:
            node, x, y = exact.groups()
            node = get_var(node)
            solver.add(node.x == int(x))
            solver.add(node.y == int(y))
        elif offset:
            node, x, y, to = offset.groups()
            node = get_var(node)
            to = get_var(to)
            solver.add(to.x + int(x) == node.x)
            solver.add(to.y + int(y) == node.y)
        elif between:
            node, a, b = between.groups()
            node = get_var(node)
            a = get_var(a)
            b = get_var(b)
            solver.add((a.x + b.x) / 2 == node.x)
            solver.add((a.y + b.y) / 2 == node.y)
        else:
            raise RuntimeError(f"Cant parse line: {line}")

    if solver.check() == z3.sat:
        result = solver.model()

        shovel = get_var("SHOVEL")
        x = get_var("X")

        print(f"Part 1: {result[shovel[0]]},{result[shovel[1]]}")
        print(f"Part 2: {result[x[0]]},{result[x[1]]}")
    else:
        print("Can't solve")


if __name__ == "__main__":
    time_it(main)
