import sys
from collections import defaultdict, deque
from itertools import product
from math import isqrt

from common.data import get_data
from common.point import Point
from common.utils import time_it


def parse_input(raw_input):
    graph = defaultdict(set)
    for line in raw_input.splitlines():
        node, children = line.split("-")
        node = int(node)
        children = map(int, children.split(","))
        for child in children:
            graph[node].add(child)
            graph[child].add(node)
    return graph


def bfs(start, graph):
    distances = {}
    distances[start] = 0
    queue = deque([start])

    while len(queue) > 0:
        top = queue.popleft()
        for next in graph[top]:
            if next in distances:
                continue
            distances[next] = distances[top] + 1
            queue.append(next)
    return distances


def main():
    raw_input = get_data(year=2026, day=6, sample="-s" in sys.argv).strip()

    graph = parse_input(raw_input)
    num_nodes = len(graph)
    grid_size = isqrt(num_nodes)

    corners = [node for node, adj in graph.items() if len(adj) == 2]
    corner_dists = {c: bfs(c, graph) for c in corners}

    # Part 1
    for node in graph:
        distances = [dist[node] for dist in corner_dists.values()]
        if len(set(distances)) == 1:
            print("Part 1:", node)
            break

    # Part 2
    for bottom_left, bottom_right in product(corners, corners):
        if bottom_right == bottom_left:
            continue
        if corner_dists[bottom_left][bottom_right] != grid_size - 1:
            continue

        positions = {}

        for node in graph:
            right = corner_dists[bottom_right][node]
            left = corner_dists[bottom_left][node]
            y = (right + left) // 2 - grid_size // 2
            x = left - y
            positions[node] = Point(x, y)

        pos_to_coords = [
            (positions[1], Point(47, 30)),
            (positions[2], Point(29, 59)),
            (positions[3], Point(56, 35)),
        ]

        (p1_idx, p1_coords) = pos_to_coords[0]
        (p2_idx, p2_coords) = pos_to_coords[1]

        if p1_idx.x != p2_idx.x:
            square_size = abs(p1_coords.x - p2_coords.x) // abs(p1_idx.x - p2_idx.x)
        else:
            square_size = abs(p1_coords.y - p2_coords.y) // abs(p1_idx.y - p2_idx.y)

        offset = Point(
            p1_coords.x - p1_idx.x * square_size, p1_coords.y - p1_idx.y * square_size
        )

        is_good = all(
            pos * square_size + offset == target for pos, target in pos_to_coords
        )

        if is_good:
            target = positions[2026] * square_size + offset
            print(f"Part 2: {target.x},{target.y}")


if __name__ == "__main__":
    time_it(main)
