import sys
from collections import Counter
from functools import reduce

from common.data import get_data


def main():
    input = get_data(year=2026, day=1, sample="-s" in sys.argv)
    inventory = [int(line) for line in input.strip().splitlines()]

    counts = sorted(Counter(inventory).items(), key=lambda x: x[1], reverse=True)

    part_1 = reduce(lambda a, b: a * b[0], counts[:3], 1)
    part_2 = reduce(lambda a, b: a * b[0], counts[-3:], 1)

    print("Part 1:", part_1)
    print("Part 2:", part_2)


if __name__ == "__main__":
    main()
