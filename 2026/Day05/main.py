import sys

from common.data import get_data
from common.utils import time_it

sys.setrecursionlimit(2**30)


def get_button(button: str):
    if button.startswith("*"):
        return lambda x: x * int(button[1:])
    if button.startswith("/"):
        return lambda x: x // int(button[1:])
    if button == "oct":
        return lambda x: int(oct(x)[2:])
    if button == "bksp":
        return lambda x: x // 10
    if "->" in button:
        return lambda x: int(str(x).replace(button[0], button[-1]))

    return lambda x: x * 10 + int(button)


def try_all_buttons_p1(start_value, buttons, reached, depth_limit=3):
    if depth_limit < 0:
        return
    reached.add(start_value)
    for button in buttons:
        try_all_buttons_p1(button(start_value), buttons, reached, depth_limit - 1)


def try_all_buttons_p2(start_value, buttons, reached):
    if start_value in reached or start_value > 9999:
        return
    reached.add(start_value)
    for button in buttons:
        try_all_buttons_p2(button(start_value), buttons, reached)


def main():
    raw_input = get_data(year=2026, day=5, sample="-s" in sys.argv).strip()

    buttons = [get_button(b[1:-1]) for b in raw_input.split()]

    possible_p1 = set()
    possible_p2 = set()

    try_all_buttons_p1(0, buttons, possible_p1, depth_limit=3)
    try_all_buttons_p2(0, buttons, possible_p2)

    print("Part 1:", sum(possible_p1))
    print("Part 2:", sum(possible_p2))


if __name__ == "__main__":
    time_it(main)
