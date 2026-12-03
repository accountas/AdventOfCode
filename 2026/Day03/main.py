import sys
from itertools import combinations

from common.data import get_data
from common.grid import Grid
from common.point import Point
from common.utils import time_it

"""
      b     a
  +-------A---+
a | . . . . . |
  D . . . . . | b
  | . . . . . |
b | . . . . . C
  | . . . . . | a
  +---B-------+
    a     b
A = (row, col)
B = (row + a + b, col + a - b)
C = (row + b, col + a)
D = (row + a, col - b)
"""


def main():
    raw_input = get_data(year=2026, day=3, sample="-s" in sys.argv)
    trees = set(Grid.from_string(raw_input).find("#"))

    simple_squares = 0
    all_squares = 0

    for point_a, point_b in combinations(trees, 2):
        delta = point_b - point_a
        a = delta[0] + delta[1]
        b = delta[0] - delta[1]

        if a % 2 != 0 or b % 2 != 0:
            continue

        a //= 2
        b //= 2

        point_c = point_a + Point(b, a)
        point_d = point_a + Point(a, -b)

        if point_c in trees and point_d in trees:
            simple_squares += a == 0 or b == 0
            all_squares += 1

    print("Part 1:", simple_squares // 2)
    print("Part 2:", all_squares // 2)


if __name__ == "__main__":
    time_it(main)
