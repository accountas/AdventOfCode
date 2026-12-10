import heapq
import sys
from collections import deque

from tqdm import tqdm

from common.data import get_data
from common.grid import *
from common.utils import time_it


def shelter_to_robot_bfs(shelter, grid, distances) -> int:
    distances[shelter] = 0
    queue = deque([shelter])
    robot_dist = -1

    while len(queue) > 0:
        top = queue.popleft()
        for next in grid.neighbours(top):
            if next in distances or grid[next] == "#":
                continue
            if grid[next] == "@":
                robot_dist = distances[top] + 1
            distances[next] = distances[top] + 1
            queue.append(next)

    return robot_dist


def a_star_robots(grid, distances_to_shelter):
    def h(node):
        return max(distances_to_shelter[robot] for robot in node)

    start_state = tuple(grid.find("@"))
    distances = {start_state: 0}

    counter = 0
    queue = [(h(start_state), counter, start_state)]

    with tqdm(desc="Searching states", unit=" state") as pbar:
        while queue:
            _, _, current_pos = heapq.heappop(queue)
            current_g = distances[current_pos]
            pbar.update(1)

            if all(grid[p] == "S" for p in current_pos):
                return current_g

            for direction in DIRECTIONS:
                new_pos = []
                for robot in current_pos:
                    maybe = robot + direction
                    if grid[maybe] == "#":
                        maybe = robot
                    new_pos.append(maybe)
                new_pos = tuple(new_pos)

                new_g = current_g + 1
                if new_g < distances.get(new_pos, float("inf")):
                    distances[new_pos] = new_g
                    new_f = new_g + h(new_pos)
                    counter += 1
                    heapq.heappush(queue, (new_f, counter, new_pos))


def main():
    raw_input = get_data(year=2026, day=10, sample="-s" in sys.argv).strip()
    grids = [Grid.from_string(s) for s in raw_input.split("\n\n")]

    part_1 = 1
    distances_to_shelter = []
    for grid in grids:
        distances = {}
        distances_to_shelter.append(distances)
        part_1 *= sum(
            shelter_to_robot_bfs(shelter, grid, distances) for shelter in grid.find("S")
        )
    print("Part 1:", part_1)

    part_2 = 1
    for grid, distances in zip(grids, distances_to_shelter):
        part_2 *= a_star_robots(grid, distances)
    print("Part 2:", part_2)


if __name__ == "__main__":
    time_it(main)
