# Restrictions on symmetry in the cubic girth-14 search

Let X be a simple cubic graph of girth at least 14 on at most 370 vertices. A subgroup of its automorphism group acts freely on vertices if no nonidentity member fixes a vertex. Such a subgroup may have involutions that reverse edges.

* The [general search](strong/README.md) gives order at most **16** for every subgroup acting freely on vertices. The [prime-order argument](prime/README.md) implies that every prime divisor of the full automorphism group order is at most **13**.
* The [order 15 and 16 searches](wide/README.md) and [21-orbit extension](wide/add21.md) give order at most **14** if the free action is cyclic or if it has no edge reversals. A larger free subgroup could only have order 16, on 352 or 368 vertices, with 4 through 6 or 3 through 9 odd diagonal entries in the quotient matrix respectively, in steps of two.
* The [odd-order calculation](odd/README.md) first gives order at most 15 for every odd-order subgroup, even with fixed vertices. This also bounds the odd part of each individual element order.
* The [order-15 extension](odd/fifteen.md) eliminates the remaining order 15. Thus every odd-order subgroup has order at most **13**, even with fixed vertices.
* For [bipartite X](bip/README.md) every prime divisor of the full automorphism group order is at most **7**. A subgroup acting freely and preserving each color class has order at most **10**. Every odd-order subgroup has order at most **9**.

These are computer-assisted restrictions. They neither settle existence nor raise the unconditional lower bound on the number of vertices. They have not received formal verification or peer review. No result here limits the full automorphism group to 16 elements.

## Inspect the saved computations

Run the following from the top of the unpacked archive. The log audits check the completeness of the recorded workload and consistency of the counts. Source code and smaller inputs are included for rerunning the actual computations.

```sh
sha256sum --quiet -c SHA256SUMS
python3 -B odd/audit.py recorded
python3 -B odd/fifteen.py recorded
python3 -B odd/auditcut.py recorded
python3 -B odd/audit23.py recorded
python3 -B odd/audit24.py recorded 22 24 20 18 16 14 12 10 8 6 4 2
cat recorded/prime/checked.log recorded/strong/check.log
cmp recorded/strong/check.log recorded/replay/strong/check.log
(cd recorded/wide && python3 -B audit.py --full16 && python3 -B audit21.py && python3 -B audit_high.py 22,12,22,4 23,13,23,4 22,10,10,8 23,11,11,8 22,8,8,12)
(cd recorded/bip && python3 -B verify.py && python3 -B audit.py)
```

## Full reproduction

Use a fresh extraction, Linux, Bash, Python 3.11 or newer, a recent C++20 compiler, GAP with the Small Groups Library, nauty headers and library, zlib headers and library, gzip, zstd and curl. Enable assertions. The original runs used GAP 4.14.0 with SmallGrp 1.5.4 and nauty 2.8.9. Execution times vary substantially with compiler flags and hardware. Allow days on a single core and at least 50 GB free disk and 16 GB memory for the entire sequence. Use the commands in order.

```sh
bash verify.sh
bash odd/reproduce.sh
bash download-more.sh
bash wide/reproduce.sh
bash wide/test21.sh
bash bip/reproduce.sh
bash odd/extra.sh
bash wide/test_high.sh
```

The first step runs the prime and general searches from bundled inputs. The second runs the odd-order calculation. The third downloads the larger [House of Graphs](https://houseofgraphs.org/meta-directory/cubic) inputs, checking SHA-256 against the supplied manifest. The remaining calculations use these files and the earlier generated data. Each search uses its own working directory. The original logs are kept separately under recorded. A different GAP or nauty release may enumerate representatives in a different order. The underlying computations were run in batches. The consolidated odd-order and remaining reproduction scripts consolidate those commands, and have not been rerun in their entirety from this archive.

## Details of the original order 17 and above runs

The supplied source is organized for a fresh run, which writes logs outside the recorded directory. The original batches used the same two small matrix generations in separate working directories. The replay checks their equality. The group label search uses the first generation for all small cases in the replay. The fast version of the search includes a forbidden-shift filter. The 20-orbit computations use four row residue classes, with the ordinary solver for part zero and the fast solver for the other three. The recorded files for each class are preserved. A different release of GAP or nauty may change representative or table order.

The verification scripts check group coverage, successful readback of all matrix rows, exact labelled graph counts, and absence of any completed lift. They rely on the correctness of the underlying software, including the finite group and automorphism computations. A reader may inspect the saved run without generating any new data. The scripts in recorded used for the optional 384-vertex isomorphism control require pynauty. No third-party Python package is needed for the main verification.

Developed with Codex using GPT-6 for [Left to Solve](https://lefttosolve.com/cs/p/cage-3-14). The comparison graph of order 372 is due to [Exoo and Kolokolnikov](https://arxiv.org/abs/2611.09000v2).
