import sys
from curses import raw
from math import sqrt, floor

from common.data import get_data
from common.point import Point
from common.utils import time_it


def main():
    raw_input = get_data(year=2026, day=8, sample="-s" in sys.argv).strip()
    seed, start, length = [l.split()[-1] for l in raw_input.splitlines()]
    start, length = int(start), int(length)

    def get_letter(idx):
        if idx < len(seed):
            return seed[idx]

        added_in_step = floor((-1 + sqrt(1 + 8 * (idx - len(seed)))) / 2)
        step_start = len(seed) + (added_in_step * (added_in_step + 1)) // 2
        idx_in_step = added_in_step - (idx - step_start)
        return get_letter(added_in_step + idx_in_step)

    def extract_password(start, length):
        full = ""
        for i in range(start - 1, start + length - 1):
            full += get_letter(i)
        return full

    print("Part 1", extract_password(start, length))
    print("Part 2", extract_password(start + 100000000000000, length))


if __name__ == "__main__":
    time_it(main)
