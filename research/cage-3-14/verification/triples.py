"""Reconstruct the orbit list and repeat every three-deletion exclusion."""
import subprocess
from pathlib import Path
from math import comb
from collections import Counter
from reps import representatives, EDGES, VERTICES

def run():
    overrides = {}
    for line in Path("parameters.txt").read_text().splitlines():
        a,b,c,limit,*extra = map(int, line.split())
        assert 3 <= limit <= 35 and all(x in VERTICES for x in extra)
        overrides[(a,b,c)] = (limit,extra)
    # The given parameters are search hints only. All representatives must pass.
    tasks = []
    total = 0
    counts = Counter()
    for case, multiplicity in representatives(3):
        limit, extra = overrides.get(case, (20, []))
        counts[limit] += 1
        total += multiplicity
        tasks.append(" ".join(map(str,[limit,*case,*extra])))
    assert len(tasks) == 10453 and total == comb(288,3)
    print("Case counts by cutoff", sorted(counts.items()), flush=True)
    with open("outer.txt","w") as f:
        for a,b in EDGES:
            if a in VERTICES and b in VERTICES:
                print(a,b,file=f)
    with open("replay.log","w") as f:
        subprocess.run(["./packing"], input="\n".join(tasks)+"\n", stdout=f, text=True, check=True)
    output = Path("replay.log").read_text().splitlines()
    assert len(output) == len(tasks)
    for task, line in zip(tasks, output):
        assert line.startswith(task+" verified ")
    print("Excluded",total,"triples in",len(tasks),"orbit checks.")
if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    run()
