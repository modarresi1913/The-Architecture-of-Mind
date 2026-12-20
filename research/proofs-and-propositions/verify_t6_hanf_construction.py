#!/usr/bin/env python3
"""Finite regression checks for the BZ-022V.2 threshold-Hanf witness.

This script checks the explicit construction for a finite grid of radii and
thresholds. It is not a proof of the universal multiplicity formulas.
"""
from collections import Counter, deque


def add_cycle(succ, color, length, pattern):
    nodes = list(range(len(color), len(color) + length))
    for i, node in enumerate(nodes):
        color.append(pattern(i))
        succ[node] = nodes[(i + 1) % length]
    return nodes


def build_pair(rho, q):
    p = 4 * rho + 2 * q + 4
    assert p % 2 == 0 and p // 2 > 2 * rho + 1

    def build(is_b):
        succ, color = {}, []
        c0a = add_cycle(succ, color, p, lambda _: 0)
        add_cycle(succ, color, p, lambda _: 0)
        add_cycle(succ, color, p, lambda _: 1)
        add_cycle(succ, color, p, lambda _: 1)
        if not is_b:
            add_cycle(succ, color, p, lambda i: i % 2)
        else:
            add_cycle(succ, color, p // 2, lambda _: 0)
            add_cycle(succ, color, p // 2, lambda _: 1)

        chain = list(range(len(color), len(color) + p))
        for i, node in enumerate(chain):
            color.append(i % 2)
            succ[node] = chain[i + 1] if i + 1 < p else c0a[0]

        assert len(color) == 6 * p
        assert sum(color) == 3 * p
        assert len(color) - sum(color) == 3 * p
        indeg = [0] * len(color)
        adj = [set() for _ in color]
        for u, v in succ.items():
            indeg[v] += 1
            adj[u].add(v)
            adj[v].add(u)
        assert all(len(adj[u]) <= 3 for u in range(len(color)))
        assert all(indeg[u] <= 2 for u in range(len(color)))
        assert all(u in succ for u in range(len(color)))
        return succ, color, adj

    return p, build(False), build(True)


def rooted_neighborhood_signature(root, rho, succ, color, adj):
    parent = {root: None}
    depth = {root: 0}
    queue = deque([root])
    while queue:
        u = queue.popleft()
        if depth[u] == rho:
            continue
        for v in adj[u]:
            if v not in depth:
                parent[v] = u
                depth[v] = depth[u] + 1
                queue.append(v)

    children = {u: [] for u in depth}
    for v, par in parent.items():
        if par is not None:
            children[par].append(v)

    def rec(u):
        parts = []
        for v in children[u]:
            if succ[u] == v:
                direction = "out"
            elif succ[v] == u:
                direction = "in"
            else:
                raise AssertionError("BFS tree edge has no function orientation")
            parts.append((direction, rec(v)))
        return (color[u], tuple(sorted(parts, key=repr)))

    # The radius ball must be a tree. A non-tree edge would be omitted by BFS;
    # explicitly verify that every induced edge is a parent-child edge.
    ball = set(depth)
    tree_edges = {frozenset((v, par)) for v, par in parent.items() if par is not None}
    for u in ball:
        for v in adj[u]:
            if v in ball and frozenset((u, v)) not in tree_edges:
                raise AssertionError("radius neighborhood unexpectedly contains a cycle")
    return rec(root)


def type_counts(rho, graph):
    succ, color, adj = graph
    return Counter(
        rooted_neighborhood_signature(v, rho, succ, color, adj)
        for v in range(len(color))
    )



def has_mixed_cycle(succ, color):
    finished = set()
    for start in succ:
        if start in finished:
            continue
        position = {}
        order = []
        node = start
        while node not in position and node not in finished:
            position[node] = len(order)
            order.append(node)
            node = succ[node]
        if node in position:
            cycle = order[position[node]:]
            if len({color[v] for v in cycle}) > 1:
                return True
        finished.update(order)
    return False

def check_case(rho, q):
    p, a, b = build_pair(rho, q)
    assert has_mixed_cycle(a[0], a[1]) is True
    assert has_mixed_cycle(b[0], b[1]) is False
    ca, cb = type_counts(rho, a), type_counts(rho, b)
    all_types = set(ca) | set(cb)
    for t in all_types:
        na, nb = ca[t], cb[t]
        if na != nb and not (na >= q and nb >= q):
            raise AssertionError(
                f"threshold mismatch rho={rho}, q={q}, counts=({na},{nb})"
            )
    # The only directed cycles are the explicit cycle components. A has a
    # mixed alternating cycle; B's cycles are all monochromatic.
    assert p // 2 > 2 * rho + 1
    assert len(a[1]) == len(b[1]) == 6 * p
    return {
        "rho": rho,
        "q": q,
        "p": p,
        "vertices": 6 * p,
        "neighborhood_types": len(all_types),
        "threshold_equivalent": True,
    }


def main():
    results = [check_case(rho, q) for rho in range(1, 5) for q in range(1, 7)]
    print(f"PASS: {len(results)} finite parameter cases")
    for item in results:
        print(
            "rho={rho} q={q} p={p} vertices={vertices} types={neighborhood_types}".format(
                **item
            )
        )


if __name__ == "__main__":
    main()
