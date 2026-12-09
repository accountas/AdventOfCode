import sys
from collections import defaultdict

import z3

from common.data import get_data
from common.grid import *
from common.utils import time_it

TRACES = {
    "-": frozenset({LEFT, RIGHT}),
    "|": frozenset({UP, DOWN}),
    "F": frozenset({DOWN, RIGHT}),
    "J": frozenset({UP, LEFT}),
    "L": frozenset({UP, RIGHT}),
    "7": frozenset({DOWN, LEFT}),
    "#": frozenset(),
}

DIRS_TO_TRACE = {dirs: trace for trace, dirs in TRACES.items() if dirs}

COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def find_ham_cycle(adj):
    print("Looking for hamiltonian cycle...")

    edge_vars = {}

    def get_edge(a, b):
        key = frozenset((a, b))
        if key not in edge_vars:
            edge_vars[key] = z3.Bool(f"{a} <-> {b}")
        return edge_vars[key]

    solver = z3.Solver()
    for node, children in adj.items():
        edges = [(get_edge(node, c), 1) for c in children]
        solver.add(z3.PbEq(edges, 2)) # SUM(edges) == 2

    def walk(start, model):
        path = [start]
        visited = {start}
        while True:
            cur = path[-1]
            nxt = next(
                (
                    child
                    for child in adj[cur]
                    if child not in visited and z3.is_true(model[get_edge(cur, child)])
                ),
                None,
            )
            if nxt is None:
                return path
            path.append(nxt)
            visited.add(nxt)

    while True:
        if solver.check() != z3.sat:
            raise RuntimeError("Unsatisfiable")

        model = solver.model()
        cycles = []
        visited = set()
        for node in adj:
            if node not in visited:
                cycle = walk(node, model)
                cycles.append(cycle)
                visited.update(cycle)

        print(f"Found solution with {len(cycles)} cycles")

        if len(cycles) == 1:
            return cycles[0]

        for cycle in cycles:
            cycle_nodes = set(cycle)
            leaving_edges = {
                get_edge(node, child)
                for node in cycle
                for child in adj[node]
                if child not in cycle_nodes
            }
            solver.add(z3.PbGe([(edge, 1) for edge in leaving_edges], 2)) # SUM(leaving_edges) >= 2 (must enter and exit the cycle)


def apply_forced_traces(pcb):
    while True:
        changed = False
        for pos in pcb.find("."):
            can_connect = set()
            must_connect = set()
            for neigh in pcb.neighbours(pos):
                if pcb[neigh] == ".":
                    can_connect.add(neigh)
                else:
                    neigh_connects = {neigh + c for c in TRACES[pcb[neigh]]}
                    if pos in neigh_connects:
                        can_connect.add(neigh)
                        must_connect.add(neigh)

            can_connect = {n - pos for n in can_connect}
            must_connect = {n - pos for n in must_connect}

            join = set()
            if len(must_connect) == 2:
                join = must_connect
            if len(can_connect) == 2:
                join = can_connect

            if len(join):
                for trace, connects in TRACES.items():
                    if connects == join:
                        pcb[pos] = trace
                        changed = True

        if not changed:
            break


def compute_cost(pcb):
    total_cost = 0
    for pos, value in pcb.items():
        if value == "." or value == "#":
            continue
        total_cost += COST[value] * (pos.x + pos.y * 1000 + 1)
    return total_cost


def build_graph(pcb):
    graph = defaultdict(set)

    # Connect empty with each other
    for a_pos in pcb.find("."):
        for b_pos in pcb.neighbours(a_pos):
            if pcb[b_pos] == ".":
                graph[a_pos].add(b_pos)
                graph[b_pos].add(a_pos)

    # Connect existing traces
    for pos, value in pcb.items():
        if value in ".#":
            continue
        for dir in TRACES[value]:
            graph[pos + dir].add(pos)
            graph[pos].add(pos + dir)

    return graph


def main():
    raw_input = get_data(year=2026, day=9, sample="-s" in sys.argv).strip()
    pcb = Grid.from_string(raw_input)
    apply_forced_traces(pcb)

    print("Part 1:", compute_cost(pcb))

    graph = build_graph(pcb)
    cycle = find_ham_cycle(graph)

    for idx in range(len(cycle)):
        prev = cycle[idx - 1]
        curr = cycle[idx]
        next = cycle[(idx + 1) % len(cycle)]
        trace = DIRS_TO_TRACE[frozenset({prev - curr, next - curr})]
        if trace == None:
            print(prev, curr, next)
        pcb[curr] = trace

    print("Part 2:", compute_cost(pcb))


if __name__ == "__main__":
    time_it(main)
