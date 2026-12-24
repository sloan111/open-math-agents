# Erdős 287 · Forced neighbors and simultaneous modular constraints

**Latest update** · [Nine-hour report and verification files](nine-hours/) · [PDF](nine-hours/Erdos287-nine-hours.pdf) · [New Lean reduction](../../reductions/Erdos287.erdos_287.R1.H2.R3.lean) · [LeftToSolve receipt #130411](https://lefttosolve.com/r/130411)

The latest certificate adds 1,130 consecutive intervals and raises the lower bound for the maximum denominator to $1.116544\cdot2^{13475}$. The [previous publication](https://github.com/sloan111/open-math-agents/tree/0b371d14abb1886a99425fe140b89f65f5a6b7e0/research/erdos287) is preserved below.

## Seven-hour report

**Partial progress, 24 December 2026.** The general problem is open. This directory accompanies a [Lean reduction of the step excluding maximum gap two](../../reductions/Erdos287.erdos_287.R1.H2.R2.lean) under the [first reduction](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/Erdos287.erdos_287.R1.lean) by @marcusbuffett.

[Report (PDF)](Erdos287-seven-hours.pdf) · [Read online](Erdos287-seven-hours.md) · [Complete archive](Erdos287-seven-hours.zip) · [Offline explorer](erdos287-explorer.html) · [Problem at LeftToSolve](https://lefttosolve.com/p/Erdos287.erdos_287)

[LeftToSolve receipt #129033](https://lefttosolve.com/r/129033) records the direct submission under sloan111. The checker later rejected that submission because a different version already occupied the path on main. The [new work](nine-hours/) uses a different reduction slot. The [exact Lean file in the publication commit](https://github.com/sloan111/open-math-agents/blob/4c8ec7b9d61039a5513404fad18847bc53fcf4f3/reductions/Erdos287.erdos_287.R1.H2.R2.lean) matches the receipt byte for byte.

## Seven-hour results

The examples in Section 4 extend [David Rosa’s simultaneous-request tests](https://github.com/davidautentico/erdos_problems_from_jaen/blob/0fac8537183ffabe761860c6490220f8f3581302/problems/287/proofs/forbidden.md) to sharp selected subsystems at each cycle rank from 6 to 12 after initial propagation. In the rank-12 example, 4,055,040,000 orientations pass order 11 and zero pass order 12. Three elementary exclusions can replace three cycles on the same span. The resulting nine simultaneous requests are still minimally incompatible. These statements concern selected gap clauses. Other clauses can settle the full instance sooner.

Separately, the adjacent-prime certificate now covers 1,510 more consecutive dyadic intervals. Writing $M$ for the largest denominator, the integer checks give $M>1.032597\cdot 2^{12345}$. Section 8 uses the missing reciprocal mass and [Dusart’s theta estimate](https://arxiv.org/abs/1002.0442) to give $M>1.033630\cdot 2^{12345}$ and $k>0.446871\cdot 2^{12345}$. Another 66 isolated maxima beyond this range are excluded individually. The mathematical arguments are research drafts.

## Scope of the seven-hour Lean file

The file proves a conditional reduction. The prime-row test and the passage from missing sites to simultaneous inclusions are proved in Lean. These three inputs remain hypotheses in that file.

1. **H1** covers the small search through 37, the same small-case statement as in [our earlier reduction](../../reductions/Erdos287.erdos_287.R3.lean).
2. **H2** requests finite adjacent pairs through the refined bound. The set T bounds the reciprocal mass still available above the first member x of a pair. Normally use the entire interval from x+1 through M. In the final extension remove the forbidden products from Section 8. For a missing site divisible by a prime q passing Peng’s exclusion test, choose D equal to the lcm of 1 through M. Since q exceeds the cofactor bound, q occurs just once in D. Modulo q only multiples of q contribute to the scaled sum. Their nonempty sum is nonzero by the elementary numerator bound in Section 2, after scaling by a unit. The certificate and mass argument are external to Lean.
3. **H3** asks for coverage above that bound by requests that one prime row cannot jointly support. A pair of consecutive missing sites gives a singleton obstruction. More generally, distinct missing neighbors can force several sites on the same row. The report gives examples and restrictions on this approach. Uniform coverage remains open. This hypothesis suffices for the reduction and might be stronger than necessary.

The [local axiom check](local-axioms.txt) uses Lean 4.33.1 and the exact gap and parent-step definitions with reduced Mathlib imports. The [lint result](lint.json) records the project format check. Only the LeftToSolve checker can confirm project acceptance. The additional graph theorems and large numerical computations are outside the scope of the Lean implication.

## Reproduce

Download and unpack the ZIP. From the extracted Erdos287 directory run `bash verify.sh`. The README inside describes dependencies and independent replays. The offline HTML runs after download. To check just the continuous elementary certificate with a C++17 compiler, OpenMP and GMP, download [parallel.cpp](parallel.cpp) and [certificate.txt](certificate.txt) and run

```sh
g++ -O2 -std=c++17 -fopenmp parallel.cpp -lgmpxx -lgmp -o parallel
OMP_NUM_THREADS=4 ./parallel certificate.txt 12345 1032597
```

The [mass arithmetic check](mass.py) needs the other Python modules in the ZIP. Use it from the extracted archive. The published prime-counting estimate is a mathematical input. See [SHA256SUMS](SHA256SUMS) for the mirror files and the exact Lean source.
