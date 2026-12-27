# Removing the order 336 possibility

This continues the free-action enumeration for group order 16. Consider the remaining case of 21 orbits. After the earlier calculations it has an odd number h ≥ 3 of odd diagonal entries. Use the same cut argument, bridgeless cubic kernels and projected tree bound. The kernel order is now at most 18. The only kernel-free possibility is a decorated cycle.

## Faster generation

Write s for a subdividing vertex with a single diagonal incidence. Write d for a subdivision with a pendant terminal carrying two diagonal incidences. A chain along a kernel edge can only be empty, d, s, ss or sss.

To verify this restriction, count the nonbacktracking walks of even lengths from zero through six starting at either end of a specified edge, adding the counts at the two ends. The projected tree argument in the main computation bounds the sum at each target by 16. For a diagonal in the quotient the two ends project to the same orbit, so count both copies. Using only the indicated chain already gives the following violations. Indices begin at zero. T denotes the terminal of a d.

| Chain | Edge at the indicated diagonal | Target | Count |
|---|---|---|---:|
| sd | T1 | T1 | 22 |
| ds | T0 | T0 | 22 |
| dd | T1 | T0 | 32 |
| ssss | 2 | 1 | 24 |

The short script chains.py counts these walks directly, retaining the reverse dart of the previous step. The two diagonal incidences at a terminal may be separate inverted edges or the two directions of a loop. Either way, immediately after such a step exactly one of these two options is excluded. Thus the counts agree. Discarding walks that leave the chain gives a lower bound. Every longer disallowed chain contains one of these four words.

## Checks

The program many.cpp appends single decorations at most three times on a given kernel edge. A double decoration uses that edge by itself. The cycle case uses all possible words with the first s fixed, allowing duplicates. With k kernel vertices there are e = 3k/2 edges. Write b = (21−k−h)/2. Choose b of the e edges for d. The other edges have lengths from zero to three, summing to h. The number of these assignments is the coefficient of x^h in (1+x+x²+x³)^(e−b). Multiply by the binomial coefficient for the first choice and by the number of bridgeless kernels. The audit recovers that kernel count from the earlier single-diagonal calculation, then checks every total. The cycle count is the number of ways of choosing the b positions of d after the fixed s.

The same projection filter and full matrix comparison reduce the list within each piece. Retained counts can overlap across pieces. The program stream.cpp tests the remaining rows in six batches, using each of the fourteen groups of order 16. Every input count, status and zero solution count is checked in audit21.py. With the earlier exclusion for h = 1 this eliminates a subgroup acting freely of order 16 at order 336.


## Upper bounds on the number of odd diagonal entries

For the remaining graphs of orders 352 and 368 use the same chain restrictions and placement formula, with 21 replaced by n = 22 or 23. The program high.cpp skips canonicalization and passes all surviving quotient rows, including duplicates, to stream.cpp. For the projection calculation it uses the vector recurrence discussed in [the order-15 extension](../odd/fifteen.md), here with threshold 16 on every target. Survivors are also checked by the scalar code. Compiling without AVX-512BW gives the scalar calculation alone. The audit uses the bridge counts from the marked-edge calculation, the original raw counts, the decoration formula and the same group checks. An empty batch requires no group runs.

| Quotient order | Odd entries from | Through | Batches |
|---:|---:|---:|---:|
| 22 | 12 | 22 | 4 |
| 23 | 13 | 23 | 4 |
| 22 | 10 | 10 | 8 |
| 23 | 11 | 11 | 8 |
| 22 | 8 | 8 | 12 |

No solution was found in the indicated ranges, checked in steps of two. The remaining possible counts are 4, 6 on 352 vertices and 3, 5, 7, 9 on 368 vertices.
