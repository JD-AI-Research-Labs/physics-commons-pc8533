# SPDX-License-Identifier: Apache-2.0
"""Finite diagnostics for the joining and order arguments. No random sampling."""
from collections import deque
from itertools import product


def curves():
    """Simple crossings in a small strip starting from (0,0)."""
    def extend(path):
        x, y = path[-1]
        if y == 4:
            yield path
            return
        for a, b in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
            if (0 <= a <= 2 and 0 < b <= 4 and (a, b) not in path
                    and (y or a == 0)):
                yield from extend(path + [(a, b)])
    yield from extend([(0, 0)])


def sections(path):
    # Vertical and horizontal edges on the integer lattice. At the integer
    # heights a section consists of points and closed horizontal intervals.
    levels = [[] for _ in range(5)]
    for (a, b), (x, y) in zip(path, path[1:]):
        if b == y:
            levels[b].append((min(a, x), max(a, x)))
        else:
            levels[b].append((a, a))
            levels[y].append((a, a))
    span = max(max(b for _, b in row) - min(a for a, _ in row)
               for row in levels)
    return levels, span


def test_order():
    # A horizontal overlap at an intermediate height between consecutive
    # integer levels implies one at an endpoint as well. J is the union
    # of all interval differences, including isolated shifts.
    paths = [sections(p) for p in curves()]
    nontrivial = checks = 0
    for (f, width), (g, other) in product(paths, repeat=2):
        intervals = [(a-d, b-c) for s, t in zip(f, g)
                     for a, b in s for c, d in t]
        # All interval endpoints are integers. Integrate exactly, retaining
        # only shifts outside the central interval of radius 2*gamma.
        for twice_gamma in (0, 1):
            units = {i for a, b in intervals for i in range(a, b)
                     if i >= twice_gamma or i+1 <= -twice_gamma}
            assert max(width, other) <= 2*twice_gamma + len(units)
            checks += 1
        if width and other:
            nontrivial += 1
    print("Curves, pairs with both spans positive, order tests",
          len(paths), nontrivial, checks)


def edge(a, b):
    return min(a, b), max(a, b)


def distance(adj, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        v = queue.popleft()
        for w in adj[v]:
            if w not in dist:
                dist[w] = dist[v] + 1
                queue.append(w)
    return dist


def reach(vertices, bonds):
    graph = {v: [] for v in vertices}
    for v, w in bonds:
        graph[v].append(w)
        graph[w].append(v)
    return graph


def test_reserve():
    # Terminal vertices are 0 and 5 in a 2 by 3 ladder. Each edge can
    # be unavailable, available but shut, or available and open.
    vertices = list(range(6))
    edges = [edge(i, i+3) for i in range(3)] + [
        edge(i, i+1) for i in [0, 1, 3, 4]]
    cases = repairs = 0
    for states in product(range(3), repeat=len(edges)):
        allowed = {e for e, v in zip(edges, states) if v}
        opened = {e for e, v in zip(edges, states) if v == 2}
        graph = reach(vertices, allowed)
        left, right = distance(graph, 0), distance(graph, 5)
        for r in range(3):
            far = {e for e in allowed
                   if all(min(left.get(i, 100), right.get(i, 100)) > r
                          for i in e)}
            cases += 1
            if 5 not in distance(reach(vertices, allowed - (far - opened)), 0):
                continue
            # Find the smallest possible number of prescribed bonds,
            # disallowing every change to an inspected far bond.
            cost = [100] * len(vertices)
            cost[0] = 0
            for _ in vertices:
                for v in vertices:
                    for w in graph[v]:
                        e = edge(v, w)
                        if e in opened:
                            cost[w] = min(cost[w], cost[v])
                        elif e not in far:
                            cost[w] = min(cost[w], cost[v]+1)
            assert cost[5] <= 2*r+2
            repairs += int(cost[5] > 0)
    print("Graph assignments with radii, positive-cost repairs", cases, repairs)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    test_order()
    test_reserve()
