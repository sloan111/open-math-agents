"""Verify the 287-vertex subgraph theorem. Standard Python 3, assertions enabled."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path
from baseline import make, excise, verify

LIMIT = 25
ORDER = 372
VERTICES = [x for x in range(ORDER) if x % 186 >= 42]
EDGES = excise(make())


def core(omit=None):
    graph = {x: [] for x in VERTICES if x != omit}
    for x, y in EDGES:
        if x in graph and y in graph:
            graph[x].append(y)
            graph[y].append(x)
    return graph


def check_orbits():
    graph = core()
    perms = json.loads(Path(__file__).with_name("permutations.json").read_text())
    maps = []
    for p in perms:
        assert sorted(p) == list(range(288))
        f = dict(zip(VERTICES, (VERTICES[i] for i in p)))
        for x in VERTICES:
            assert sorted(f[y] for y in graph[x]) == sorted(graph[f[x]])
        maps.append(f)
    seen = set()
    for start in (42, 90):
        orbit = [start]
        for x in orbit:
            for f in maps:
                if f[x] not in orbit:
                    orbit.append(f[x])
        print("Orbit of", start, "has size", len(orbit))
        seen.update(orbit)
    assert seen == set(VERTICES)


def distances(graph, terminals):
    d = {}
    for x in terminals:
        dist = {x: 0}
        q = [x]
        for u in q:
            for v in graph[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    q.append(v)
        for y in terminals:
            d[x, y] = dist[y]
    return d


# A branch is a tuple of (terminal, depth) in left-to-right leaf order.
# This order and the depths uniquely encode the ordered full binary tree.
def decode(branch):
    it = iter(branch)
    def read(depth):
        nonlocal current
        x, h = current
        if h == depth:
            current = next(it, None)
            return x
        assert h > depth
        return (read(depth+1), read(depth+1))
    current = next(it)
    tree = read(0)
    assert current is None
    return tree


def short_trees(graph, terminals):
    d = distances(graph, terminals)
    for x, y in combinations(terminals, 2):
        if d[x, y] >= 13:
            yield (x, y)
    branches = {1: [((x, 0),) for x in terminals]}

    def compatible(a, b):
        for x, h in a:
            for y, k in b:
                if d[x, y] + h + k + 2 < 14:
                    return False
        return True

    @lru_cache(None)
    def joins(i, j):
        return [(a, b) for a, b in product(branches[i], branches[j])
                if (i < j or a <= b) and compatible(a, b)]

    for size in range(2, (LIMIT-1)//2 + 1):
        branches[size] = [
            tuple((x, h+1) for x, h in a+b)
            for i in range(1, size//2+1) for a, b in joins(i, size-i)
        ]
    print("Rooted branch counts", [len(v) for v in branches.values()])
    for i, j, k in combinations_with_replacement(branches, 3):
        if k > i+j or i+j+k >= LIMIT:
            continue
        for a, b in joins(i, j):
            for c in branches[k]:
                if j == k and b > c:
                    continue
                if compatible(a, c) and compatible(b, c):
                    yield (decode(a), decode(b), decode(c))


# Root at each internal vertex in turn, taking a canonical ordering of its
# children. Negative numbers label new vertices. Labels on leaves are fixed.
def signature(edges):
    if len(edges) == 1:
        return "edge" + str(sorted(edges[0]))
    graph = {}
    for x, y in edges:
        graph.setdefault(x, []).append(y)
        graph.setdefault(y, []).append(x)
    def encode(x, parent):
        if x >= 0:
            return str(x)
        return "(" + ",".join(sorted(encode(y, x) for y in graph[x] if y != parent)) + ")"
    return min(encode(x, None) for x in graph if x < 0)


def as_edges(tree, start):
    if len(tree) == 2:
        return [tree]
    edges = []
    def make_node(subtree):
        nonlocal start
        if isinstance(subtree, int):
            return subtree
        start -= 1
        node = start
        for child in subtree:
            edges.append((node, make_node(child)))
        return node
    make_node(tree)
    return edges


def published_completion(core_graph):
    # Treat the terminal ends of the edges as separate leaves.
    outer = set(core_graph)
    missing = set(range(ORDER)) - outer
    def label(x):
        return x if x in outer else -x-1
    extra = [(label(x), label(y)) for x, y in EDGES if x in missing or y in missing]
    roots = {-x-1 for x in missing}
    ans = []
    while roots:
        q = [roots.pop()]
        for x in q:
            for u, v in extra:
                y = v if x == u else u if x == v else None
                if y in roots:
                    q.append(y)
                    roots.remove(y)
        component = [(u, v) for u, v in extra if u in q or v in q]
        assert len(component) == 2*len(q)+1
        ans.append(signature(component))
    return sorted(ans)


def try_edges(graph, edges):
    # Return success with all edges installed or failure with none installed.
    def can_add(x, y):
        if x == y or len(graph.get(x, ())) >= 3 or len(graph.get(y, ())) >= 3:
            return False
        if not graph.get(x) or not graph.get(y):
            return True
        left, right = {x}, {y}
        a, b = [x], [y]
        for _ in range(6):
            a = [v for u in a for v in graph[u] if v not in left]
            b = [v for u in b for v in graph[u] if v not in right]
            left.update(a)
            right.update(b)
            if not left.isdisjoint(right):
                return False
        return True

    for index, (x, y) in enumerate(edges):
        if not can_add(x, y):
            undo(graph, edges[:index])
            return False
        graph.setdefault(x, []).append(y)
        graph.setdefault(y, []).append(x)
    return True


def undo(graph, edges):
    for x, y in reversed(edges):
        graph[x].pop()
        graph[y].pop()


def check_case(omit):
    graph = core(omit)
    target = published_completion(graph)
    terminals = [x for x in graph if len(graph[x]) < 3]
    leaves = sum(3-len(graph[x]) for x in terminals)
    min_trees = (len(graph) + leaves - ORDER + 1)//2
    threshold = LIMIT*min_trees - leaves
    print("Omit", omit, "vacancies", leaves, "minimum trees", min_trees, "weight needed", threshold)
    candidates = {}
    for tree in short_trees(graph, terminals):
        e = as_edges(tree, 0)
        if try_edges(graph, e):
            undo(graph, e)
            candidates[signature(e)] = tree
    keys = sorted(candidates, key=lambda key: len(as_edges(candidates[key], 0)))
    sizes = [(len(as_edges(candidates[key], 0))+3)//2 for key in keys]
    weights = [LIMIT-r for r in sizes]
    print("Feasible individual trees by leaf count", sorted(Counter(sizes).items()))
    successes = 0
    # Two copies of a single labelled tree cannot coexist. A cherry would
    # repeat and give a 4-cycle, or a direct edge would repeat.
    def pack(options, total, offset, chosen):
        nonlocal successes
        if total >= threshold:
            assert sorted(keys[i] for i in chosen) == target
            assert sum(sizes[i] for i in chosen) == leaves
            assert all(len(row) == 3 for row in graph.values() if row)
            assert offset == len(VERTICES)-1-ORDER
            successes += 1
            print("Sufficient packing", [sizes[i] for i in chosen], "matches the published graph")
            return
        viable = []
        bound = total
        for i in options:
            e = as_edges(candidates[keys[i]], offset)
            if try_edges(graph, e):
                viable.append(i)
                bound += weights[i]
                undo(graph, e)
        for pos, i in enumerate(viable):
            if bound < threshold:
                break
            e = as_edges(candidates[keys[i]], offset)
            if not try_edges(graph, e):
                raise AssertionError("inconsistent incremental test")
            pack(viable[pos+1:], total+weights[i], offset-(sizes[i]-2), chosen+[i])
            undo(graph, e)
            bound -= weights[i]
    pack(range(len(keys)), 0, 0, [])
    assert successes == 1


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    assert verify(ORDER, EDGES) == 14
    check_orbits()
    check_case(42)
    check_case(90)
    print("Both 287-vertex cases verified.")
