# Erdős 287 · Prime powers and simultaneous constraints

**Partial progress, 24 December 2026.** Any counterexample would have maximum denominator $M>1.116544\cdot2^{13475}$ and more than $0.482718\cdot2^{13475}$ terms. The question remains open.

[Report (PDF)](Erdos287-nine-hours.pdf) · [Read online](Erdos287-nine-hours.md) · [Research archive](Erdos287-nine-hours.zip) · [Offline explorer](Trace-287.html) · [Lean reduction](../../../reductions/Erdos287.erdos_287.R1.H2.R3.lean) · [LeftToSolve problem](https://lefttosolve.com/p/Erdos287.erdos_287)

[LeftToSolve receipt #130411](https://lefttosolve.com/r/130411) tracks the direct submission by @sloan111 and its checker status. The [Lean file in the publication commit](https://github.com/sloan111/open-math-agents/blob/f3798eccfa6e6c3666a221dc066b8177f599ec8d/reductions/Erdos287.erdos_287.R1.H2.R3.lean) matches the receipt byte for byte.

## Evidence and scope

- The adjacent-pair certificate has 12,949 consecutive rows including 1,130 new intervals. Both primes on the last row use 38 auxiliary primes for a stronger residue test. The maximum-denominator bound needs no prime-counting estimate.
- Sections 3 and 4 give a proposed entropy argument for reciprocal lists and a four-step count raising the asymptotic joint cutoff to $M^{0.66}$. The finite result at $M^{0.90}$ has a restriction on the number of relevant prime bases. Section 5 relies on [David Rosa's drafts](https://github.com/davidautentico/erdos_problems_from_jaen/tree/c4b159d53261e3cbbcaab3d93805460f67f110af/problems/287). These arguments need independent review.
- Section 6 gives a selected subsystem on the span from 330,000 to 1,000,000. Its 1,442 prime equations and 1,475 selected gap clauses pass the pairwise probability tests but fail consistency on triples. Every individual constraint is essential. The archive includes all 1,475 deletion witnesses and an independent checker. The example omits other adjacencies and lies inside the previously excluded range.

## What Lean checks

The [new file](../../../reductions/Erdos287.erdos_287.R1.H2.R3.lean) reduces [the step excluding maximum gap exactly two](https://lefttosolve.com/p/Erdos287.erdos_287.R1.H2) from the [first reduction by @marcusbuffett](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/Erdos287.erdos_287.R1.lean). It proves that an exact representation induces a legal choice on every selected prime row by clearing denominators and discarding terms outside that row. A missed adjacent pair may depend on the whole collection of row choices.

The three inputs to the implication are as follows.

1. **H1** covers the small search through 37.
2. **H2** requires adjacent forbidden sites through the stated bound. For an interval with upper end $U$ and row prime $p$, take $D$ to be the lcm through $U$. Since $p^2>U$, the nonmultiples contribute zero modulo $p$. Put $J=\lfloor U/p\rfloor$ and let $d$ be the lcm through $J$. On the multiples $pj$ the weights $D/(pj)$ equal $d/j$ times the common unit $D/(pd)$ modulo $p$. The row exclusions in Section 2 therefore apply at each smaller maximum covered by that interval. The harmonic mass above the lower member $x$ of a forbidden pair is below one by $U<ex$ and integral comparison, with small cases checked separately. See the [comparison script](match.py) and [output](match.txt).
3. **H3** asks for a family of prime rows on every remaining candidate span for which all choices of legal local patterns miss an adjacent pair. This is open. A single impossible adjacent pair suffices, and more general joint conflicts are permitted. The example illustrates this mechanism without establishing universal coverage.

The [local axiom check](local-axioms.txt) used Lean 4.33.1 with reduced imports and the original gap and parent-step definitions. The [format check](lint.json) used the project linter. The computation, bounds and analytic arguments remain outside the formal implication.

## Reproduction

Extract the ZIP and run `bash verify.sh` from the extracted root. The faster `bash verify.sh --extension` trusts the previously verified prefix by digest and reruns all 2,260 new primality witnesses. See the [replay log](extension-replay.txt). For the bound alone, use [the certificate](certificate.txt) and [the C++ verifier](parallel.cpp).

~~~sh
g++ -O3 -std=c++17 -fopenmp parallel.cpp -lgmpxx -lgmp -o verify
OMP_NUM_THREADS=4 ./verify certificate.txt 13475 1116544
~~~

From the mirror repository root, run `python3 research/erdos287/nine-hours/match.py /path/to/extracted/src` for the comparison with H2. The [checksums](SHA256SUMS) are relative to this directory. The report preserves the research session as completed before publication.
