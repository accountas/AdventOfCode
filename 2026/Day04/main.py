import sys

from common.data import get_data
from common.utils import time_it


def min_period(barcode):
    for period in range(1, len(barcode)):
        if all(len(set(barcode[idx::period]) - set("?")) <= 1 for idx in range(period)):
            return period
    return len(barcode)


def main():
    raw_input = get_data(year=2026, day=4, sample="-s" in sys.argv).strip()
    barcodes = [l.strip() for l in raw_input.splitlines()]

    print("Part 1:", sum(map(min_period, barcodes)))
    print("Part 2:", min_period("".join(barcodes)))


if __name__ == "__main__":
    time_it(main)
