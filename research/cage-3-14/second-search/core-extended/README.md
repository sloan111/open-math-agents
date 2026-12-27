# An obstruction to embedding a paired 2-factor with 96 terminals

Let H be a 2-factor on 192 vertices together with 96 new terminals, each joined to a different pair in a partition of the cycle vertices. Suppose a subgroup of order at least 24 acts by automorphisms of H and is free on the 192 cycle vertices. In any simple cubic graph of girth at least 14 on at most 370 vertices, every copy of H would need **at least 4 additional edges between its terminals**. This says nothing about the existence of copies with more extra edges.

The induced case below proves this for zero edges. For the remaining cases see [extra terminal edges](flip/extras.md). The same group is used to remove equivalent choices before adding the extra edges. The completed graph can have trivial symmetry.

To check the additional log records run `python3 -B flip/edges.py`. For a full rerun, after both of the main reproduction scripts below, run the following from the archive root.

```sh
for tool in single two three; do
  g++ -O3 -march=native -std=c++20 -iquote shells flip/$tool.cpp -o flip/$tool
done
python3 -B flip/edges.py --run
```

## Induced case with pair swaps

The obstruction holds whenever a subgroup of order at least 24 acts freely on the **192 cycle vertices** of the core. Its action on the other 96 vertices can have stabilizers. Start with the [base case](shells/README.md) and then the [extension](flip/proof.md). Both steps are needed for the general conclusion.

After checking the original evidence as described below, check the additional quotient list and records.

```sh
python3 -B flip/checkwords.py
python3 -B flip/audit.py reference/logs
```

To regenerate the extension, use `bash flip/validate.sh` after `bash shells/validate.sh`. The extended search can take additional CPU hours. The optional independent distance replay applies to the first calculation. That calculation was also rerun from a fresh archive with the same stage counts. The flip directory contains the separate program for pair stabilizers and its own original logs are under reference/logs.

## First calculation


The [statement, proof and scope](shells/README.md) concern cubic graphs of girth at least 14 on at most 370 vertices. They do not provide a smaller graph. The result is computer-assisted.

## Check the saved evidence

Use an ordinary Python 3.10 or later with assertions enabled. Run all commands from this directory.

```sh
sha256sum -c SHA256SUMS
python3 shells/checkwords.py
python3 shells/audit.py reference/logs
python3 shells/control.py
```

These steps independently check the small quotient shape list and the isomorphism of the positive control, and audit the counts in the recorded logs. They do not rerun the searches.

## Reproduce the searches

Use a fresh copy, Linux, a recent C++20 compiler, the nauty development headers and library, GAP with the Small Groups Library, Python 3, and Bash. All input data and multiplication tables needed for the computation are included. The GAP step regenerates and compares the tables. Different library versions can order the elements differently. The labels in the control file use the recorded ordering.

```sh
bash shells/validate.sh
```

This generates the quotients, removes isomorphic copies, applies the tree and completion tests, audits their output and runs the positive control. The directory reference contains the original logs. The most expensive stage can take hours. The compiler selects the vectorized distance comparison on machines with AVX-512BW and a scalar comparison otherwise.

For an extra check after the searches, rebuild the last two programs with scalar comparisons and periodic independent breadth-first checks on the current graph. This reruns the 1,986 cases left by the first packing stage and compares the resulting lists at the intermediate cutoffs.

```sh
g++ -std=c++20 -O3 -march=native -DSCALAR -DCROSSCHECK shells/nodirect.cpp -o shells/checked-no
g++ -std=c++20 -O3 -march=native -DSCALAR -DCROSSCHECK shells/root.cpp -o shells/checked-root
bash shells/independent.sh
```

The checks and searches are local. No problem-desk client or credentials are included. The optional generator words.py requires pynauty if used to replace the small input word files. The independent standard-library check of those files is sufficient for reproduction.
