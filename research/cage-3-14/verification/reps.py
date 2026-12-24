"""Generate representative sets of deleted vertices by direct orbit traversal."""
from verify import *
import sys
from math import comb

def representatives(k):
    check_orbits()
    perms = json.loads(Path(__file__).with_name("permutations.json").read_text())
    # Encode each set in colexicographic order to keep the visitation array small.
    size = comb(288, k)
    seen = bytearray(size)
    ranks = [[comb(i, j+1) for i in range(288)] for j in range(k)]
    def rank(u):
        return sum(row[x] for row, x in zip(ranks, u))
    total = 0
    for u in combinations(range(288), k):
        h = rank(u)
        if seen[h]:
            continue
        seen[h] = 1
        q = [u]
        for a in q:
            for p in perms:
                b = tuple(sorted(p[x] for x in a))
                h = rank(b)
                if not seen[h]:
                    seen[h] = 1
                    q.append(b)
        total += len(q)
        yield tuple(VERTICES[x] for x in u), len(q)
    assert total == size == sum(seen)

if __name__ == '__main__':
    for k in map(int, sys.argv[1:]):
        with open('cases%d.txt' % k, 'w') as f:
            for subset, count in representatives(k):
                print(*subset, count, file=f)
    with open('outer.txt', 'w') as f:
        for a,b in EDGES:
            if a in VERTICES and b in VERTICES:
                print(a, b, file=f)
