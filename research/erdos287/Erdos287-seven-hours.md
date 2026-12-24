# Erdős 287 · Forced neighbors and simultaneous modular constraints

December 23–24, 2026

# What the combined method establishes

Let $1<n_1<\cdots<n_k$ be integers, $k\ge 2$, with reciprocal sum one. [Erdős problem 287](https://lefttosolve.com/p/Erdos287.erdos_287) asks whether some consecutive denominators differ by at least three. I found neither a complete proof nor a counterexample. The example $2,3,6$ shows why the number three would be sharp.

## How one forced choice can rule out another

A prime that cannot divide any selected denominator creates missing sites at all its multiples. Under the gap restriction, both immediate neighbors of a missing site must be present if they lie in the span. The old test finishes when two missing sites are consecutive. In the combined test, two distant omissions can require two multiples of the same prime power. The question becomes whether a **single** choice of multiples can meet both requirements while satisfying a modular equation.

* **After propagation**, the examples in Section 4 extend Rosa's sharpness examples to cycle ranks six through twelve. At rank twelve, 4,055,040,000 orientations pass at order eleven and none pass at twelve. Three elementary prime exclusions replace three cycles, reducing this rank to nine on the same span. Each single-clause deletion has a checked assignment. A separate rank-four example has no logically forced edge direction even at order three. Under these flexibility and sharpness hypotheses, one row must lie on every cycle.
* One example needs 16 forced inclusions to fail. Each of the 16 ways to release one inclusion has a checked witness. The construction isolates the logical effect of simultaneous requests in a selected subsystem.
* Two much larger examples exclude intervals using two separate forced inclusions. Their intervals are inside the old continuous range. The combined method also excludes **66 distinct isolated maxima** above the new continuous bound. These results use prime powers at the center and neighboring primes with verifiable primality certificates.
* The general analysis limits where this strategy can work. For $M$ the largest denominator and $L=\log M$, a prime-power row $P>\sqrt M$ with $M/P\ge670000 L^4(\log L)^2$ can always meet all direct requests of the elementary adjacent-prime test at one exact valuation. This threshold is below $L^6$ throughout the remaining range. The asymptotic exponent drops to $3+o(1)$. Section 6 shows how to remove long rows while retaining the intermediate ones when the rank and the number of unprotected pins are small enough. Sections 5–7 give the arguments for review.

## Continuous range

Separately, the adjacent-prime chain and the missing-mass estimate of Section 8 give
$$
 M>1.033630\cdot 2^{12345},\qquad k>0.446871\cdot 2^{12345}.
$$
The elementary verifier alone gives $M>1.032597\cdot2^{12345}$. The continuous certificate adds 1,510 consecutive dyadic intervals to the [original submission](https://github.com/lefttosolve2/open-math-agents/pull/333331). The [independent Lean project](https://github.com/mmayasaurus/erdos-287-lean/commit/19c30ce3236134b39ca7cc576d148aea2b2bfa66) had already raised the coefficient at exponent 10835 from $1.059$ to $1.05922$. The new chain was checked computationally. I do not claim a Lean formalization of it or independent review of the mathematical arguments.

[Peng's asymptotic theorem](https://hexagonmath.org/2612.00039v1) covers sufficiently large maxima. The interval between our calculation and that theorem is still enormous. A useful next target is a uniform argument at the intermediate row heights where direct requests can propagate to other rows.


# Forced inclusions on a prime power

Let $S$ be a counterexample, $A=\min S$, $M=\max S$. Integral comparison gives $A-1\le M/e$. In the other direction
$$
 \log(M/A)\le \sum_{i<|S|}(n_{i+1}-n_i)/n_i<2,
$$
so $A>0.1353M$. These roundings follow from $2.718<e<2.71829$ by the Taylor series. For $d\ge1$ set $D_d=\operatorname{lcm}(1,\ldots,d)$ and $C_d=D_d\sum_{j=1}^d1/j$. If $q$ is prime and $q>C_{\lfloor U/q\rfloor}$, every multiple of $q$ at most $U$ is impossible whenever $M\le U$. Indeed, multiply the reciprocal identity by $qD_{\lfloor U/q\rfloor}$ and reduce modulo $q$. The multiples contribute a nonnegative integer less than $q$, so none occurs. All other terms are zero modulo $q$. This is the exclusion test used in our earlier work, following [Peng](https://hexagonmath.org/2612.00039v1).

Let $P=p^f$ be a power of a prime and $K=\lfloor U/P\rfloor<p$. The top row is the set of multiples $jP$ with $j\le K$. Multiplying the reciprocal identity by $P$ and reducing modulo $p$ gives
$$
 \sum_{jP\in S}j^{-1}=0\pmod p .
$$
Terms of lower valuation vanish after cancellation. Work throughout with $V\le M\le U$. Take $I=[l,K]\cap\mathbb Z$ with $1\le l\le1+\lfloor0.1353 V/P\rfloor$, so $I$ contains all possible cofactors.

For each $a$ in a set $F\subseteq I$, exhibit a prime $q$ passing the exclusion test at $U$ and dividing $aP+\tau$, $\tau=\pm1$. Require both $aP$ and $aP+\tau$ to be at most $V$ and at least $U/2.718$. The adjacent pair is inside $[A,M]$ by the strict harmonic rounding and integrality. Hence $aP$ is forced. If $V=U=M=bP$ the endpoint $b$ can also be added directly to $F$. A contradiction results if
$$
 -\sum_{a\in F}a^{-1}\ \notin\ 
 \left\{\sum_{j\in E}j^{-1}: E\subseteq I\setminus F\right\}\pmod p.
$$
The same test applies if the pins come from any other valid source. This is the zero-target support test from [David Rosa's work on simultaneous requests](https://github.com/davidautentico/erdos_problems_from_jaen/blob/0fac8537183ffabe761860c6490220f8f3581302/problems/287/proofs/forbidden.md), with the earlier adjacent-prime test supplying the forced sites. We call the selected rows a **star** when the only contacts between them are the specified ones from an outer prime to the center.

## A minimal star with sixteen requests

For $P=p=65839$, take $l=6$, $K=39$, $V=2567721$, $U=2633559$. The table lists signed $a$ and $q$. The sign specifies $\tau$ and the cofactor is $|a|$.

| Signed cofactor | Prime | Signed cofactor | Prime |
|---:|---:|---:|---:|
| 15 | 493793 | 27 | 888827 |
| $-17$ | 559631 | 28 | 1843493 |
| 18 | 1185103 | $-30$ | 282167 |
| $-20$ | 1316779 | 31 | 204101 |
| $-21$ | 691309 | $-32$ | 2106847 |
| $-22$ | 482819 | $-33$ | 1086343 |
| 23 | 252383 | 34 | 2238527 |
| $-26$ | 1711813 | 35 | 384061 |

The 18 remaining sites attain 60,584 different residues. The target 2,632 is absent. Releasing **any one** of the 16 requests makes the equation solvable. In the order of increasing cofactor, the numbers of completions after a single release are $2,4,2,5,4,4,1,6,6,6,7,2,6,6,4,10$. Witness lists are in the replay log. The outer primes force no adjacent pair of omissions by themselves. Even inspecting every site through $U$ gives exactly the displayed contacts and no others between these rows. Thus the conflict genuinely uses joint support in this subsystem. It occurs **during** propagation of compulsory inclusions. It gives no lower bound on the Boolean order needed **after** propagation in Rosa's cycle-rank theorem. Other primes outside the subsystem can already settle the same small interval.

There is also a fixed-span minimality check. Fix $A=378574$, $M=2633559$. Drop any one outer row, take the corresponding central witness, omit the multiples of the remaining outer primes and include every site off the remaining rows. Alternatively, drop the central row and omit just the outer multiples. In either case endpoints are included and no two omissions are consecutive. This proves feasibility of every proper row subsystem, using all its gap clauses. Dropping just one required gap clause instead also works by using the corresponding central witness while keeping all the outer omissions.

Even the size of the reciprocal sum is adjustable on this fixed span. In each of the row-deletion examples the nearly full set has sum at least $\log((M+1)/A)-105/A>1$. Keep the prescribed row bits, all other odd sites, the endpoints and the neighbors of all omissions in the prescribed rows. The new sum is at most
$$
 1/A+\tfrac12\log(M/A)+(3\cdot105+2)/A<1 .
$$
For the first two terms, compare the odd reciprocals after the first to integrals on the preceding intervals of length two. For the strict inequalities use $6.9<M/A<7$ and $1.9<\log 6.9<\log 7<1.95$. Reinsert the remaining sites one at a time. This gives allowed sums bracketing one to within $1/A$, preserving all retained row equations. It does not give exact equality.

## Other examples

The same checker gives a 13-request example with $p=122597$ on **all** cofactors $1,\ldots,35$, with no use of the lower bound for $A$. It also gives examples with seven requests at $107^2$ and six at $37^3$. These are selected examples, with no assertion of maximality. The data file gives the order, prime, exponent, least and greatest cofactor, the number of original candidate sites, then pairs of signed cofactor and prime. The candidate count is discovery metadata only.


# Two forced sites at large prime powers

These examples use actual prime neighbors at the top valuation of a different prime. Each pin can be met individually in that equation. The table gives the center $P$, the two primes, the inclusive interval of excluded maxima and the cofactors used.

| Center | Outer primes | Range of $M$ | Cofactors |
|:--|:--|:--|:--|
| $36973^{87}$ | $10P+1,16P+1$ | $16P+1$ to $23P-1$ | $3$ to $22$ |
| $32467^{364}$ | $14P-1,18P+1$ | $18P+1$ to $22P-1$ | $1$ to $21$ |

For the first center the two primes force $10P$ and $16P$. The other cofactors give 36,139 residues, missing the one required to meet both requests. For the second they force $14P$ and $18P$. The 19 remaining cofactors give 29,098 residues. Neither pair of outer rows has adjacent omitted sites by itself. These two intervals demonstrate the method at sizes around $10^{398}$ and $10^{1643}$. Earlier work already excludes these ranges.

## A forced neighbor and the actual maximum

Let $P=1097^{1219}$ and suppose $M=12P$. The prime $6P-1$ forces $6P$. The endpoint requires $12P$. In the row modulo 1097 the sets of cofactors
$$
 \{4,5,6,7,9\},\qquad \{3,5,7,9,12\}
$$
witness the two separate requests. Even giving the row every cofactor from 1 to 12, no set containing both has reciprocal sum zero modulo 1097. The verifier finds just 720 residues on the free sites. In this example the other omitted multiple $12P-2$ is two units from the endpoint, so its omission alone does not exclude the endpoint.

For $P=353^{1689}$ and $M=12P$, the prime $6P+1$ again forces $6P$. This time the lower bound for the minimum matters. Since $A>0.1353M>P$, the cofactors are $2,\ldots,12$. The two requests pass separately and fail together. Including cofactor 1 would produce the spurious joint witness $\{1,3,4,6,7,8,12\}$. This example has $\log_{10} M\approx4304.27$.

The larger search certified 71 distinct maxima by this last type of argument, including the two examples above. Of these, 66 lie above the final continuous cutoff. None of the counts adds the intervening maxima. A screened prime candidate is counted only after the primality and row checks below.

## Primality certificates for the outer rows

Here $P=p^f$ with $p$ prime by trial division. Both sign tests check $(P-1)^2>q$.

For $q=aP+1$ a witness $w$ gives $t=w^{(q-1)/p}\bmod q$ with $t^p=1\bmod q$ and $\gcd(t-1,q)=1$. At every prime divisor $r$ of $q$, the order of $w$ divides $q-1$ but does not divide $(q-1)/p$. Hence $P\mid r-1$ and $r>\sqrt q$, proving primality.

For $q=aP-1$ use the recurrence
$$
 V_0=2,\quad V_1=w,\quad V_{n+1}=w V_n-V_{n-1}.
$$
Check $q$ odd, $\gcd(w^2-4,q)=1$, $V_{q+1}=2\bmod q$ and $\gcd(V_{(q+1)/p}-2,q)=1$. For every prime divisor $r$, a root $z$ of $X^2-wX+1$ in the quadratic extension of $\mathbb F_r$ has $V_j=z^j+z^{-j}$. Equality to 2 is equivalent to $z^j=1$. The order of $z$ is divisible by $P$ as above. Frobenius sends $z$ to itself or its inverse, so $P\mid r-1$ or $P\mid r+1$. Again $r\ge P-1>\sqrt q$. The code uses $V_{2j}=V_j^2-2$, $V_{2j+1}=V_j V_{j+1}-w$ and $V_{ij}(w)=V_i(V_j(w))$.

All 56 outer prime certificates for the isolated maxima passed both the GMP and the pure Python checks. The four examples in this section also have a standalone Python replay. In the order of the interval table the witnesses are $(2,2)$ and $(3,2)$. The two endpoint examples with bases 1097 and 353 use 3 and 2 respectively.

## How the search was organized

The center comes first. For each small prime $p$ and a cofactor interval, a meet-in-the-middle search finds pairs supported separately and impossible together. Raising $p$ to a high power changes the size of the denominators but leaves this top-level equation unchanged as long as $K<p$. For each useful pair of even cofactors the search considers the two signs at each site. It sieves $ap^f\pm1$ for many exponents using successive modular inverses of $p^f$.

An early apparent success at $P=1621^{104}$ was discarded. The outer primes $6P+1$ and $12P+1$ already forbid the consecutive positions $12P+2$ and $12P+1$ once both are in range. For the retained examples the checker explicitly enumerates every outer multiple through the upper endpoint and verifies the contacts. The search tests sufficient conditions and carries no completeness claim.


# Higher-order tests after propagation

The 16 requests in Section 2 were already compulsory. We now ask a different question. Once all individual implications have been propagated, how many **remaining** requests on a row must be checked together? [David Rosa, *How many simultaneous requests must a prime row support?*](https://github.com/davidautentico/erdos_problems_from_jaen/blob/0fac8537183ffabe761860c6490220f8f3581302/problems/287/proofs/forbidden.md), proves sufficiency of order $r$ in a component of cycle rank $r\ge1$ and supplies sharp examples at ranks two through five. The certificates below extend this list.

**Finite result.** At each $r=6,7,\ldots,12$ there is a selected subsystem of actual prime equations with zero targets and actual consecutive pairs, of cycle rank $r$ after propagation, that passes order $r-1$ and fails order $r$. Deleting any one selected gap clause or any one selected prime equation restores feasibility.

## Which conditions are imposed

Take every multiple in $[m,M]$ of each selected prime $p>M^{11/20}$. Its bits must satisfy $\sum_j x_{jp}/j=0\bmod p$. A selected edge $(x,y)$ with $|x-y|=1$ requires at least one of its sites present. As in Rosa's examples, there are no endpoint requirements and only the listed gap clauses are imposed. The primes have disjoint rows since two such primes have product greater than $M$.

In each auxiliary clause one site is impossible on its own row and forces the opposite site, called a pin. In the rank-twelve example, 682 of the 854 pins follow just from the elementary test in Section 2. The remaining pins use exact support on their auxiliary row. Remove the covered edges. Each remaining contact is individually optional on its row given all the pins. No individual implication remains.

Orient each remaining edge toward a site chosen to cover it. At order $k$, for each row require that every subset of at most $k$ **distinct** sites requested by this orientation be supported along with the pins. Different subsets may use different witnesses. This measures the order at the end of the initial propagation, before taking consequences of the orientation clauses.

| Rank | Interval | Center | Rows | Edges | Pins | Passing at order $r-1$ |
|---:|:---|---:|---:|---:|---:|---:|
| 6 | 12,199–36,595 | 1,373 | 49 | 54 | 263 | 31,360 |
| 7 | 18,100–50,000 | 1,373 | 52 | 58 | 290 | 80,640 |
| 8 | 19,856–54,400 | 991 | 80 | 87 | 456 | 720,896 |
| 9 | 70,080–192,000 | 3,583 | 78 | 86 | 437 | 1,720,320 |
| 10 | 101,470–278,000 | 4,931 | 132 | 141 | 759 | 79,073,280 |
| 11 | 152,205–417,000 | 4,931 | 137 | 147 | 807 | 1,013,760,000 |
| 12 | 152,205–417,000 | 4,931 | 146 | 157 | 854 | 4,055,040,000 |

Rows and edges count the connected graph after pinning. Its cycle rank is edges minus rows plus one. The auxiliary rows number 254, 281, 431, 426, 743, 796 and 843 respectively. Every interval is within the old continuous exclusion. These results concern the strength required of the local test on selected clauses. They give no lower bound on the difficulty of the complete instance, where other clauses can settle the question immediately.

## Why all the requests meet at one row

The edges split into $r$ groups sharing just the central row. Each group has one cycle and touches one central site. The noncentral rows each have two distinct contact sites. With their pins imposed they can cover either one but cannot cover both. The two incidences at a repeated site can both be covered by selecting that one site.

For example, a group at rank six consists of four pairs
$$
 (34325,34326),\quad(32419,32418),\quad(16209,16210),\quad(32420,32419).
$$
Omit $34325=25\cdot1373$. Then $34326=18\cdot1907$ is required, excluding $32419=17\cdot1907$ in its row. This requires both $32418=18\cdot1801$ and $32420=20\cdot1621$. They exclude $16209=9\cdot1801$ and $16210=10\cdot1621$, contradicting the third pair. Thus the group requests cofactor 25 at the center. No single edge initially forced it.

For every group the checker enumerates directions, rejecting simultaneous requests for the two distinct contacts of any noncentral row. Each group must send a request to the center. At rank twelve the numbers of allowed orientations in the individual groups are $10,11,12,4,4,4,10,15,4,4,5,4$. The center at 4931 has cofactors 31 through 84. After the 28 initial pins it receives twelve requests
$$
 34,36,37,49,50,52,53,54,58,64,69,83 .
$$
Releasing one at a time gives $2,3,2,3,3,2,3,3,4,3,6,5$ solutions. Keeping all twelve gives zero. By downward closure every proper subset is supported. The product of the group counts gives 4,055,040,000 orientations at each order from two through eleven. All fail at twelve.

**Replacing a cycle by a single adjacent prime.** The group requesting 58 starts with $285998=58\cdot4931$ next to $285999$. Its opposite neighbor $285997$ is prime and has only one multiple in the span. Omit the entire group of ten edges, the nine noncentral rows it used and their auxiliary clauses. Add just the pair $(285998,285997)$. This pins cofactor 58 before orientation, leaving eleven requests. The original group contributed four orientations. The remaining product is exactly a quarter of the old count. The new certificate is verified separately, including minimality.

## Independent checks and limits

The discovery code uses modular inverses and bit sets to find incompatible pairs and assemble groups on disjoint primes. The checker clears denominators and counts subsets by their integer numerator modulo each prime. For the orientation test it uses the group decomposition. To verify minimality separately, the archive gives a concrete assignment for every clause deletion, 4,596 across these seven examples. Each line satisfies every prime equation and violates exactly the removed clause. Removing a prime equation also suffices. Take a solution missing an incident clause and set all sites on the freed row present. The other equations are unchanged and the gap clauses are monotone.

The examples are vulnerable to a stronger procedure. Once the pair constraints are known, each group by itself forces its request in every passing orientation. Deducing **all** such logical consequences and repinning the center detects the conflict. Thus these examples establish sharpness at the stated stage only. The next example addresses this distinction at rank four.

## Three substitutions in the same equation

The same rank-twelve example permits **three independent replacements**. Two use composite neighbors. In each identity the factor on the right written last is prime.
$$
\begin{aligned}
 50\cdot4931-1 &= 246549=3\cdot82183,\\
 54\cdot4931-1 &= 266273=7\cdot38039,\\
 58\cdot4931-1 &= 285997.
\end{aligned}
$$
At $M=417000$ the respective cofactor bounds are $5,10,1$. The elementary numerators $C_k$ are $137,7381,1$, each smaller than its prime. Every displayed neighbor is therefore missing. Each replacement discards a whole group and all pins on its noncentral rows, then adds one gap clause forcing the same central site. We impose the new clauses only for the chosen replacements.

| Replaced | Rank | Rows | Edges | Pins | Passing at order $r-1$ |
|:--|---:|---:|---:|---:|---:|
| None | 12 | 146 | 157 | 854 | 4,055,040,000 |
| 50 | 11 | 139 | 149 | 800 | 1,013,760,000 |
| 54 | 11 | 124 | 134 | 728 | 270,336,000 |
| 58 | 11 | 137 | 147 | 807 | 1,013,760,000 |
| 50, 54 | 10 | 117 | 126 | 674 | 67,584,000 |
| 50, 58 | 10 | 130 | 139 | 753 | 253,440,000 |
| 54, 58 | 10 | 115 | 124 | 681 | 67,584,000 |
| 50, 54, 58 | 9 | 108 | 116 | 627 | 16,896,000 |

Here $r$ is the rank in the second column. Every entry has zero passing orientations at order $r$. Replacing the three groups divides the original count by $4$, $15$ and $4$, respectively. With all three replaced, the central row has 31 pins and nine remaining requests. The original forty required sites are identical in every case. Moving some of them into the initial pins leaves a minimally incompatible set of the others, by the single releases already checked. The remaining groups have disjoint noncentral rows, so their orientation counts are unchanged.

Minimality also transfers. For deletion of a retained clause, restrict its original witness to the retained rows. Each replaced group was intact in that witness, hence its central site was present. For deletion of a new clause, start instead with the witness deleting the first edge in its old group. That edge could only fail if its central site was absent. The other replaced groups still force their sites. All newly introduced outer rows may be set empty.

The scripts `substitute.py` and `project_deletions.py` check these reductions. The first and fourth rows already occur in the main list. The other six give 5,051 projected assignments, checked against every retained equation and gap clause. These variants show how the elementary exclusions change the order of joint support required on one fixed span.

## A rank-four example with no forced direction

The cited paper gives a rank-three example in which every direction survives the pair test. Here is an example at rank four in which **every remaining edge can still point either way at order three**. The interval is $[26000,73500]$. The center at 1877 has cofactors 14 through 39 and initial pins
$$
 15,21,25,26,30,32,34,36,37,38.
$$
The connected graph has 28 rows and 31 edges. There are 177 pin clauses on 173 auxiliary rows, with 145 pins coming from the elementary test. Each of the four groups is a simple cycle through the center. Their other rows are disjoint. The possible central contacts of the four cycles are
$$
 \{17\},\qquad \{14,29\},\qquad \{19,39\},\qquad \{22,35\}.
$$
The first cycle uses both neighbors of $17\cdot1877$. The other three cycles return at different sites from their departure.

No noncentral row can cover both contacts, and either contact alone is supported. Each cycle must request at least one central site since it has one more edge than noncentral rows. For each choice of one entry from every displayed group the central equation has no solution. All eight such tests fail, and removing any one of the four requests in each test gives a solution. Thus order four detects the contradiction.

The two cyclic orientations of each cycle, independently, already give 16 ways to pass order three. They reverse every edge one group at a time. The full enumeration gives $9,6,10,10$ possible orientations of the individual cycles consistent with the other rows. All $5,400$ combinations pass orders two and three. None passes order four. The 208 single-clause deletions have direct assignments in the archive.

This distinction matters for propagation. Repeatedly fixing directions logically forced by the order-three clauses does nothing here. But **cofactor 17 is requested in every passing orientation**, because either central edge of its cycle requests that same site. A procedure looking for forced sites can pin 17. The remaining three groups then give forbidden triples. The example separates these two deductions.

## A restriction from cuts between cycles

The following argument applies generally after the initial propagation. It uses the positive-indegree balancing argument in Rosa's Section 3, applied separately on each side of a cut.

**Claim.** Let a connected component of cycle rank $r\ge3$ pass order $r-1$ but fail order $r$. Partition its vertices into two connected sides each containing a cycle. In every passing orientation at order $r-1$, all cut edges point out of the **same** side, and that side has exactly one cycle. In particular, if every edge is flexible at order $r-1$, no two cycles are vertex-disjoint.

To prove the claim, fix a passing orientation and freeze the cut edges. On each side balance indegrees, counting incoming cut edges as well. If a vertex has total indegree zero, follow directed internal paths until reaching a vertex of total indegree at least two. Such a path exists. Otherwise all vertices reachable from the start except the start have exactly one incoming edge, already internal to the reachable set. No edge leaves that set within the side, so connectivity forces it to be the whole side. The number of its internal edges would be smaller than the number of vertices, contrary to the cycle.

Reverse a shortest such path. The start gains a single request, every internal vertex exchanges one single request for another and the last loses a request. Individual support after propagation and downward closure preserve all tests. Repeating removes all zero indegrees on both sides without changing any cut direction.

Let $s,t$ be the two internal cycle ranks, $d$ the number of cut edges and $i$ the number pointing into the first side. The largest indegree on each side is at most
$$
 s+i,\qquad t+d-i,
$$
respectively, by subtracting one for every other vertex. These bounds are positive integers with sum $r+1$. If both are at least two, neither exceeds $r-1$. The balanced orientation would then be exact because each row's entire request set was tested. This contradicts failure at order $r$. Therefore one bound equals one, proving that the corresponding side has rank one and every cut edge points out of it.

Could the outgoing side vary? Then $s=t=1$ and $d=r-1\ge2$. Use the internal directions on each side from the passing orientation in which that side receives **all** cut edges. Give the cut mixed directions. Each row now receives a subset of its requests in one passing orientation, so this combination passes order $r-1$. That contradicts the preceding paragraph. Finally, two disjoint cycles would give the required connected partition by growing their two vertex sets until every vertex has been assigned.

This rules out a class of graphs in the search for examples that resist direction fixing. In the rank-four certificate the four cycles all share the same row. The result places no bound on the number of such cycles.

**Consequence for a decision procedure.** In a component with two disjoint cycles and rank $r\ge3$, order $r-1$ suffices **if one may also fix logically forced directions and rerun propagation**. Choose a cut as above. If any cut edge can point either way in passing orientations, the claim guarantees feasibility. Otherwise fix the directions, pin the requested sites and remove the cut edges. The two remaining ranks are each at most $r-1$. Propagation can only lower them, so Rosa's theorem decides each side at the same order. This uses logical implication in the truncated orientation formula, which can itself be costly.

## A single row meeting every cycle

**Theorem.** Suppose $r\ge3$, order $r-1$ passes and order $r$ fails. If every edge can point either way in some passing orientation at order $r-1$, **one vertex lies on every cycle**.

First remove hanging trees until minimum degree is at least two. This preserves rank and all hypotheses on the remaining edges. Restriction only loses requests, and one can extend over the removed trees by pointing away from the attachment.

Call an orientation balanced if every vertex has positive indegree. Any one edge can be frozen while balancing a passing orientation. Apply the preceding path reversal with that edge removed, counting its incoming request. Every remaining component contains a cycle. This follows from rank for a nonbridge. For a bridge each side has minimum internal degree two except possibly one vertex of degree at least one, so it has at least as many internal edges as vertices.

In a balanced passing orientation some vertex needs indegree at least $r$, or all requests would be tested together. There are $n-1+r$ edges on $n$ vertices. Thus one vertex has indegree $r$ and all others have indegree one. Call the former vertex the center.

**Two different centers.** Let $A,B$ be balanced passing orientations with distinct centers $u,v$, respectively. They cannot share an incoming edge at $v$. Indeed consider just the edges on which they differ, directed as in $A$. Outdegree minus indegree is $r-1$ at $v$, $1-r$ at $u$ and zero elsewhere. There is a directed path from $v$ to $u$ by summing the imbalance on the vertices reachable from $v$.

Reverse a simple such path in $A$. If the old edge into $v$ was shared, its two incoming edges now both point into $v$ in $B$, hence are supported since $r-1\ge2$. Vertex $u$ retains a tested subset of $r-1$ requests. All other vertices have one supported request. That would give an exact solution.

Thus both centers have degree at least $r+1$, by symmetry. Since $\sum(\deg-2)=2r-2$, each has degree $r+1$ and every other vertex has degree two. Suppressing chains of degree-two vertices leaves parallel connections between $u,v$ and possibly loops. A loop at $v$ would be a cycle directed consistently in each orientation because its interior vertices have indegree one. In $A$ this cycle supplies the single incoming edge at $v$. Reverse the cycle in $A$ if necessary to share that edge with $B$, still passing, a contradiction. The same holds at $u$.

Hence there are $r+1$ internally disjoint paths between the two centers. Both centers meet every cycle. Each path is directed consistently, and the two orientations must be exact reversals since they share no incoming edge at either end. Comparing any third balanced passing orientation with the one of opposite center proves there are exactly two.

**One center.** If every balanced passing orientation has the same center $v$, any cyclic component of $G-v$ already consumes its whole indegree internally. Every attachment to $v$ must point toward $v$ in all balanced passing orientations, hence in every passing orientation by the frozen-edge argument. Flexibility rules this out. Thus $G-v$ is a forest.

If no vertex meets every cycle, a passing order-$(r-1)$ orientation that can be varied in every edge direction therefore guarantees feasibility. Otherwise fix a forced direction in the pruned graph, pin its request and remove the edge. The remaining ranks drop, so propagation and Rosa's bound suffice at the same order.

## A counting test at a fixed center

Keep the hypotheses of the preceding theorem and work in the pruned graph. Suppose all balanced passing orientations have the same center $v$. Remove $v$ to obtain trees $T_1,\ldots,T_s$. Let $d_i$ count the edges from $v$ to $T_i$, **with multiplicity** even if two use the same central site. Every $d_i\ge2$ by minimum degree. Counting edges gives $\sum_i(d_i-1)=r$.

**Necessary condition.** Let $N_v$ count all solutions on the central row satisfying its initial pins, ignoring the remaining edges. Then
$$
 N_v\ \ge\ \sum_i\binom{d_i}{2}
       \ =\ r+\sum_i\binom{d_i-1}{2}.
$$
The stronger test is to check each pair separately, as follows.

In every balanced passing orientation, the vertices of $T_i$ have indegree one. The tree has one fewer internal edge than vertices, so precisely one attachment points from $v$ into $T_i$. Conversely we can give each tree one chosen incoming attachment and direct its internal edges away from that entry vertex. Every noncentral vertex then has one individually supported request. The only remaining test for an exact solution is support for the other attachments at the center.

Say an attachment is missing from a central solution if its central site is absent. Call a tree deficient if at least two of its attachments are missing. Every central solution has a deficient tree. Otherwise choose the missing attachment as the entry in each tree, choosing any entry where none is missing. The construction just given would solve the system.

Fix any pair of different attachments $e,f$ of one tree $T_i$. By flexibility and balancing with one frozen edge, there is a balanced passing orientation in which $e$ is the entry to $T_i$. Its center receives $r$ requests. Discard just the one from $f$. The other $r-1$ are supported together. Any central solution witnessing this has at most one missing attachment in every other tree, and only $e,f$ can be missing in $T_i$. Thus **both must be missing**, and $T_i$ is the unique deficient tree. This identifies the pair from the solution itself. Different pairs require different witnesses, proving the bound.

In the flexible rank-four example, removing the common row leaves four paths with two attachments each. This is the only possible center because every other vertex has degree two. The attachment pairs in cofactor notation are
$$
 (17,17),\quad(14,29),\quad(19,39),\quad(22,35).
$$
There are 31 central solutions containing the pins. Exactly $7,4,2,4$ have just the indicated tree deficient, respectively. The other 14 have more than one deficient tree. The script `center_count.py` enumerates all $2^{16}$ choices of free central sites.

For a proposed center and grouping, a missing class of witnesses rules out this form of sharpness before the internal edges of the trees are searched. The test is only necessary. The case of two possible centers in the preceding theorem requires separate treatment.


# A uniform bound on the height of an obstructed row

The result here concerns the modular and adjacency tests. It gives an upper limit on the range of a **direct** interaction. It does not bound chains that pass through intermediate heights.

Put $L=\log M$. A site $y$ has height at most $K$ for this test if $y$ has a prime-power divisor $Q\ge M/K$. Ignore the site if $y$ is outside $[1,M]$. The height of a row with modulus $P=p^e$ is $H=M/P$. Use the exact stratum $n=Pj$ with $p\nmid j$, so the local weights are $j^{-1}\bmod p$. Use at most two specified signs $\tau\in\{-1,1\}$. For a used sign, protect *every* site $n$ such that $n+\tau$ has height at most $K_\tau$, even if the neighbor is never actually omitted. Write $K_\tau=1$ as a bookkeeping factor for unused signs. Endpoints are protected separately.

**Proposition.** Let $M$ be sufficiently large, $1\le K_\tau\le\sqrt M$ and $P=p^e>\sqrt M$. Put
$$
 U=\log(LK_-K_+),\quad v=\sqrt{U\log U},\quad J=LK_-K_+\exp(200v).
$$
If $H\ge J$, the unprotected even sites strictly between $M/2$ and $M$ have subset sums of their local weights covering every residue modulo $p$. The conclusion survives deleting any further $\lfloor J\exp(-12v)\rfloor$ of these sites. The threshold is uniform over all choices. In particular every prescription on the protected sites, including requiring all of them simultaneously, leaves a solution of any single stratum equation. In the application with forced inclusions, start with all other sites present and use a subset of the reserved sites as omissions.

This proof combines a construction of cofactors by the Chinese remainder theorem with the integer-lift argument of [Rosa, *Coordinating odd and even deletions*, §2](https://github.com/davidautentico/erdos_problems_from_jaen/blob/0fac8537183ffabe761860c6490220f8f3581302/problems/287/proofs/parity.md). The latter counts small phases in a dense set. Here the usable set can be sparse. We build two extra prime factors into its members so that the error in a modified phase count is smaller than its density. All asymptotics below are uniform, with $U\to\infty$. The prime number theorem for dyadic intervals is sufficient.

## Building a common set of even sites

Take $b$ to be the first power of two at least $2H/J$ if $p$ is odd, and the first power of three at least $2H/J$ otherwise. Thus $2H/J\le b\le6H/J$, $p\nmid b$ and $bP$ is even. Use sites
$$
 n=bPj,\qquad H/(2b)<j<3H/(4b),\qquad p\nmid j .
$$
This is an interval of length at least $J/80$ in $[1,J]$. Its weights are $b^{-1}j^{-1}$. Write $Y=\exp(v)$, $S=\exp(40v)$, $R=L\exp(60v)$. All three prime pools below exclude $p$. For large $M$ the pools are disjoint and contain no prime factor of $b$.

For each used sign take $m_\tau=\lceil(\log K_\tau)/v\rceil+2$ distinct primes in $[Y,2Y]$, with no prime used for both signs. Write $d_\tau$ for the product, taking $1$ for an unused sign. Require
$$
 d_\tau\mid bPj+\tau .
$$
Each used product is at most $K_\tau\exp(4v)$ since $U/v=o(v)$. Even after deleting any one prime it exceeds $K_\tau$. Thus $bPj+\tau$ cannot have a prime-power divisor $Q\ge M/K_\tau$. Dropping the prime of $Q$ from $d_\tau$ if necessary would give a divisor coprime to $Q$ greater than $K_\tau$, which is impossible. The squarefree choice handles powers of small primes as well as primes.

Also require $r s\mid j$ for primes $r\in[R,2R]$, $s\in[S,2S]$. For each choice the modulus $D=rs\prod d_\tau$ is at most $4LK_-K_+\exp(108v)$. Provided the $d_\tau$ are coprime to $b$, these conditions give one class modulo $D$. Excluding $p\mid j$ leaves at least $J/(200D)$ choices for large $M$. Insist that no other prime in $[Y,2Y]$ divides either of the used neighbors. The loss is at most
$$
 \sum_{Y\le\ell\le2Y\ {\rm prime},\ \ell\nmid D}
 2\left(J/(D\ell)+1\right)=o(J/D),
$$
since a prime dividing $bP$ gives no such divisibility. This makes the two lists of small primes unique for a counted $j$. It is impossible for a listed prime to divide both neighbors.

The reciprocal sum over each of the $r,s$ pools is $\gg1/U$. The reciprocal sum of the weights $1/\prod d_\tau$ over choices of the two lists is at least
$$
 (c_0/v)^m/m!\ge \exp(-3v),\qquad m=\sum_{\tau\ \mathrm{used}}m_\tau\le U/v+6
$$
for a fixed $c_0>0$. Indeed, choose in order, losing at most $m/Y$ of the $\gg 1/v$ reciprocal mass at each choice, then divide by at most $m!$. The log loss is bounded by $m\log(vm/c_0)\le(1+o(1))v$ for $m>0$. Each $j$ occurs for at most $O(U^2)$ choices of $(r,s)$ since $\log J=U+200v$. It follows that at least $J\exp(-5v)$ distinct $j$ survive. Denote this set by $T$.

## Small residues in the reserved set

Fix $0<h<p$, absorbing the unit $b^{-1}$ into $h$. Let $a_j$ be the centered integer representative of $hj^{-1}\bmod p$, with any consistent tie convention. We show that at most $J\exp(-8v)$ members of $T$ have $|a_j|\le p/(10S)$, uniformly in $h$.

Count pairs $j=xs$ for such $j$, allowing all representations with $s$ in its prime pool and $x$ divisible by some $r$ in its pool. We have $x\le J/S$. For fixed $x$ all $s a_{xs}$ are identical, since they agree modulo $p$ and have magnitude at most $p/5$. Write this integer as $b_x$. Then
$$
 x b_x=h+k_x p,\qquad |k_x|\le2J.
$$
Every counted column prime $s$ divides $h+k_xp$. Two distinct values of $k_x$ can have only $O(U)$ common columns since these primes divide their difference and are different from $p$.

Let $w=\exp(-10v)$. The $x$ with fewer than $w S$ columns cost at most $wJ$ pairs. Among the others there are $O(1/w)$ distinct $k_x$. Otherwise take $\lceil4/w\rceil$ representatives with different values. Their columns would occupy at least $4S-O(U/w^2)>2S$ integers by the first two inclusion-exclusion terms, which is impossible. For each such $k$, the nonzero integer $h+kp$ has log absolute size $O(L)$ as $J\le\sqrt M$ and $p\le M$. It has $O(L)$ prime factors. Each corresponding $x$ is divisible by one of these factors of size at least $R$. Hence at most $O(LJ/(RS))$ choices of $x$ are possible per value, with at most $2S$ columns each. The total cost is
$$
 wJ+O(LJ/(wR))\le J\exp(-8v).
$$

After the allowed further deletions there remain at least $J\exp(-5v)/2$ sites of phase magnitude greater than $1/(10S)$ at every nonzero frequency. Thus the energy, the sum of the squares of distances to an integer, is at least
$$
 J\exp(-85v)/200 > L .
$$
For independent fair subset bits the magnitude of the normalized characteristic function there is bounded by $\exp(-2L)$ using $|\cos(\pi t)|\le\exp(-2\|t\|^2)$. The sum of all nonconstant magnitudes is smaller than one. Fourier inversion gives positive probability at every residue. This proves the proposition.

## Consequences and scope

* For the elementary exclusion $q>C_{\lfloor M/q\rfloor}$, with $C_d=\operatorname{lcm}(1,\ldots,d)\sum_{i\le d}1/i$, every such $q$ exceeds $M/(2L)$ eventually. This follows from $\log\operatorname{lcm}(1,\ldots,d)\sim d$. Use $K_-=K_+=2L$. Direct requests from all these omissions, even with both endpoints prescribed, can never overload a stratum of height $H\ge L^{3+o(1)}$, with the threshold given explicitly as $J$ above. If requests all come from one fixed side the exponent drops to $2+o(1)$. More generally, a pair of heights $K_-,K_+$ has cost proportional to their product up to the factor $L\exp(200v)$.
* For simultaneous use, take a set of short rows at prime powers $Q\ge M/K$ with $K\le\sqrt M$ and a disjoint set of long strata above $\sqrt M$ satisfying the proposition with both thresholds $K$. Exclude any overlap of short and long **sites**. Suppose the short sites have been assigned without adjacent omissions and with endpoints included if applicable. Include all other sites provisionally. Each long stratum can hit any prescribed local residue by deletions on its reserve. Reserves are disjoint since distinct bases give prime powers whose product exceeds $M$ and equal bases use exact valuations. Every deletion is even, hence no two deletions are adjacent. Neither neighbor is an omitted short site. The proof works for any fixed span $[A,M]$ with $A\le M/2$.
* For several successive strata of the same base, process from highest exponent down. When the higher digits already agree, the next required residue is determined by the carry. The proposition allows any such value. This does not repair a mismatch in an intervening digit. In particular, one unconditional application with no digit issue takes just the rows of primes greater than $\sqrt M$, of heights at most $K$ or at least $J$. The restricted system extends every satisfying short assignment to all those long rows.
* One cannot ignore the middle heights in the full problem. They may send new requests not protected here. Neither the exact sum nor the existence of a forbidden component follows from this extension. The threshold is asymptotic and the displayed large constants are unsuitable as a numerical test at our finite endpoint.


# An explicit cutoff for direct requests

Let $L=\log M\ge7500$, a range covering every remaining maximum by the earlier certificate. Choose $X\ge L$, put $u=\log X$ and write
$$
 B(X)=670000\, L X^3u^2 .
$$
At a prime-power stratum $P=p^e>\sqrt M$ of height $H=M/P$, protect the endpoints and all sites adjacent to multiples of **any** prime power $Q\ge M/(2X)$.

**Claim.** If $H\ge B(X)$, the local weights at unprotected even sites strictly between $M/2$ and $M$ have subset sums covering every residue modulo $p$. This remains true after removing any further $\lfloor H/(400u^2\log H)\rfloor$ of those sites.

Take $X=L$ for the elementary adjacent-prime test. Indeed if $q\le M/(2L)$ then $k=\lfloor M/q\rfloor\ge2L-1$ gives $\log C_k\ge\vartheta(k)>L$ by the estimate below, ruling out $q>C_k$. The sufficient height $B(L)=670000 L^4(\log L)^2$ is below $L^6$, since $670000\cdot9^2<7500^2$ and $(\log L)/L$ decreases.

Use [Dusart's Theorem 5.2](https://arxiv.org/abs/1002.0442) in the form
$$
 |\vartheta(y)-y|<3.965 y/\log^2 y\quad(y\ge 2),
 \qquad\vartheta(y)=\sum_{r\le y,\ r\ \mathrm{prime}}\log r .
$$
In particular the relative error is below $0.05$ for $y\ge 2L$.

## A set of available sites

Use $b=2$ for odd $p$ and $b=1$ otherwise. Sites have the form $bPxs$, with $s$ prime and $x$ integral. Put
$$
 H'=H/b,\quad S=3Lu^2,\quad
 S<s\le1.4 S,\quad 0.51 H'/S<x<0.70 H'/S.
$$
Exclude $s=p$ and $p\mid x$. Each site is even and lies strictly between $M/2$ and $M$. The $x$ interval has length $T=0.19 H'/S\ge21000 X^3$ by $H\ge B(X)$. The theta estimate has relative error below $0.021$ at and above $S$ since $\log S>14$. Thus the column interval supplies at least $0.34 S/\log S$ primes even after removing $p$.

For fixed $s$ take the primes $d$ in $(2X,16X]$ other than $p$ and $s$, and write $\mu$ for the sum of their reciprocals. We use
$$
 \mu-1/(2X) > 1.40/u,\qquad \mu < 2.29/u .
$$
Indeed the sum of $(\log d)/d$ over the full interval is between $0.95\log8-0.10$ and $1.05\log8+0.10$ by partial summation. Divide by $\log(16X)$ or $\log(2X)$ respectively, and allow $1.5/X$ in the lower bound for the two excluded primes and the subtracted term. Here $\log(16X)<1.312u$ and $u/X<0.0012$.

Call a pool prime a witness on a given side if it divides the corresponding neighbor $bPxs\pm1$ to exponent exactly one. If each side has a witness, neither neighbor has a prime-power divisor $Q\ge M/(2X)$. If the base of $Q$ differs from the witness, their product exceeds $M$. If it is the same, the exact valuation rules it out since $16X<M/(2X)$ by $B(X)\le H<\sqrt M$.

We count $x$ with witnesses on both sides, allowing several witnesses. For each ordered pair of distinct witnesses give the site weight one, less one half per additional witness on either side. With $a,c\ge1$ witnesses on the two sides the total weight is
$$
 ac\left(1-\tfrac12(a+c-2)\right)\le1 .
$$
Indeed for $a+c\ge4$ it is nonpositive, and for $a+c=2,3$ it is one. If either side has no witness the weight is zero.

For each ordered pair $d_-,d_+$ let $D=d_-d_+$. The two divisibilities give one class for $x$ modulo $D$. Excluding $p\mid x$ and divisibility by either extra power leaves at least $(1-1/p-1/X)T/D-4$ choices. For each different pool prime $d$, divisibility on a specified side costs at most $T/(Dd)+1$ by the same progression count. Charge half on each side. The two listed primes cannot divide the opposite neighbor. The number of pool primes is at most $1.05\cdot16X/\log(2X)<1.87X$. The weight for this pair is therefore at least
$$
 (1-1/p-1/X-\mu)T/D-4-1.87X
 >\begin{cases}
 0.70\,T/D& p>100,\\
 0.21\,T/D& p\le100.
 \end{cases}
$$
Here $T/D\ge21000X/256$. Summing over pairs, use $\sum 1/D\ge\mu(\mu-1/(2X))>1.40^2/u^2$.

## A uniform phase estimate

Fix a nonzero frequency $h$ modulo $p$, absorbing $b^{-1}$. Write $a_{xs}$ for the centered integer lift of $h/(xs)$ modulo $p$. For fixed $x$, all pairs with $|a_{xs}|\le p/(3S)$ give the same integer $s a_{xs}$. They are congruent modulo $p$ and have absolute value at most $1.4p/3<p/2$. Thus their distinct column primes divide the same nonzero integer $xs a_{xs}$ of absolute value at most $Mp/(3PS)\le M$. There are at most $L/\log S$ such columns per $x$. For $p\le100$ there are none, since $p/(3S)<1$.

Combine the last two counts. For $p>100$, the number of pairs left after removing the small phases exceeds
$$
 \left(0.34\cdot3\cdot0.70\cdot1.40^2-1-1/T\right)TL/\log S>0.38TL/\log S .
$$
For $p\le100$ use $0.34\cdot3\cdot0.21\cdot1.40^2>0.38$ instead. A given $j=xs$ occurs for at most $\log H/\log S$ distinct column primes. Hence more than $0.38TL/\log H$ distinct sites have large phases. Since $0.08TL\ge0.08\cdot0.095H/(3u^2)>H/(400u^2)$, the permitted removal still leaves at least $0.30TL/\log H$ such sites. The energy exceeds
$$
 \frac{0.30TL}{9S^2\log H}
 \ \ge\ \frac{0.30\cdot0.095HL}{9S^3\log H}
 \ \ge\ L\frac{0.30\cdot0.095\cdot670000 X^3}{54\cdot3^3L^2u^5}>L.
$$
For the last bounds use monotonicity of $H/\log H$, $\log B(X)\le6u$, $X^3/L^2\ge X$, and $X/u^5\ge7500/9^5$. The resulting factor exceeds $1.6$. Fourier inversion as in Section 5 proves the claim.

## Consequences for propagation

At the start of the range $L=7500$, the protected neighbors include all prime-power multiples of height at most 15,000 when $X=L$. The upper limit on where these direct requests can fail is $B(7500)\approx1.69\cdot10^{23}$. This is still too large to enumerate all cofactor sets.

Consider first the model with prime labels above $\sqrt M$. Keep rows of height at most $2X$ and at least $B(X)$, leaving the intervening rows unconstrained. Every assignment on the shorter rows compatible with their equations, gap clauses and endpoints extends to all the longer rows for **arbitrary** local targets. Start with every other site present and delete in the even reserves. No deletion touches a missing site from the first group or another deletion.

The variable $X$ also gives a necessary condition for a larger minimal obstruction as defined in Section 7. If a row of height $h\ge B(L)$ is essential, take $X$ solving $B(X)=h$. More than $h/(400(\log X)^2\log h)$ distinct sites on this row must touch rows of height **greater** than $2X$. Otherwise remove all these contacts from the reserve and extend an assignment satisfying the other rows. Each neighboring row accounts for at most two contacts, one per sign. This forces many other rows and makes the lower bound on their heights explicit. It does not prevent a chain of interactions through the middle heights.

## Combining the height estimate with the cycle rank

The estimates above give an exact reduction that **keeps the intermediate rows** when the interaction graph is sparse. Consider the prime-row model in Section 4, now allowing all distinct primes $p>\sqrt M$ with their multiples in a span $[A,M]$ where $A\le M/2$. Use any selected gap clauses and a consistent set of required inclusions. Propagate unsupported incidences first. Assume that no contradiction was detected, so every remaining incidence is individually supported.

Put $X=L$ and, for height $h\ge B(L)$, define
$$
 R(h)=\left\lfloor\frac{h}{400(\log L)^2\log h}\right\rfloor .
$$
Let $a(v)$ count existing pins in row $v$ other than endpoints and pins protected by the height estimate. In particular, **none of the direct requests from the elementary adjacent-prime test need be counted**. Pins introduced later by propagation must be counted unless they too are protected.

**Deletion rule.** In a connected component of cycle rank $r\ge1$, peel vertices of degree at most one and their incident edges. A remaining vertex $v$ of height $h\ge B(L)$ can then be deleted with all its edges whenever
$$
 a(v)+2r\le R(h).
$$
The original component is feasible if and only if the reduced graph is feasible. One may repeat the rule using the current ranks.

Indeed removing a leaf preserves feasibility in both directions. Extend a solution by asking the leaf to cover its one edge, possible by individual support. Isolated rows already support their pins. In the remaining graph every degree is at least two, and $\sum_v(\deg(v)-2)=2r-2$. Thus no degree exceeds $2r$, including parallel edges. Ask $v$ to cover every incident edge. At most $a(v)+2r$ additional sites must be kept out of its even reserve. The explicit claim supplies a solution with all these sites and all protected pins present. Distinct row primes have disjoint sites, so this extends any solution of the remaining graph. Restriction gives the other implication. A sharper implementation can count just the distinct required sites that actually use the reserve.

For scale, throughout the remaining range,
$$
 \frac{h}{400(\log L)^2\log h}
 \ge \frac{670000 L^4}{2400\log L}
 \ge \frac{670000\cdot7500^4}{2400\cdot9}>9\cdot10^{16}.
$$
Here $\log B(L)\le6\log L$ and $L^4/\log L$ increases. Thus even at rank $4\cdot10^{16}$ one can delete these rows with up to $10^{16}$ unprotected pins per row. The rank is that of the residual graph before these deletions. The estimate gives no bound on how many pins earlier propagation produced.

For sharpness at order $r\ge3$, Section 4 gives a further saving. In a balanced passing orientation at order $r-1$ the unique center receives only $r$ edges. If the next order fails and its height is at least $B(L)$, then $a(v)+r>R(h)$ there. Otherwise the whole orientation extends. Under direction flexibility this center meets every cycle, linking the structural and arithmetic restrictions at the same row.


# How large must a minimal obstruction be?

The following consequence of the reserve construction also uses the ratio along a path of adjacent multiples, related to [Rosa's cycle calculation](https://github.com/davidautentico/erdos_problems_from_jaen/blob/0fac8537183ffabe761860c6490220f8f3581302/problems/287/proofs/cycle-identities.md). We allow paths whose return need not be an exact affine identity. Counting closely spaced rational slopes will suffice.

Fix an integer span $[A,M]$ with $2\le A\le M/2$. Take a set of distinct primes $p>\sqrt M$ up to $M$. For each such row impose
$$
 \sum_{A\le jp\le M} x_{jp}/j=0\pmod p .
$$
Require both endpoints, impose the gap clauses on the span, and set sites outside the chosen rows to present. A subsystem obtained by deleting rows also restores their sites to present. Call a set of rows **minimal** if infeasible but every proper subsystem is feasible. Write $h(p)=M/p$ and $H=\max h(p)$. Form a graph joining two rows when they have adjacent sites. There are no arbitrary interior pins.

**Claim.** For every $\epsilon>0$ there are constants $C$ and $t$ depending only on $\epsilon$ such that if $M$ is sufficiently large and $H\ge(\log M)^C$, the ball of radius $t$ about a row of height $H$ in a minimal system contains at least
$$
 H^{-\epsilon}\max\{H,\min(H^2,\sqrt{M/H})\}
 \quad\text{distinct rows}. \tag{1}
$$
In particular, up through $H=M^{1/5}$ the lower bound is $H^{2-\epsilon}$. Beyond that range it is at least $M^{1/3}H^{-\epsilon}$. The count concerns the primes needed to prove infeasibility of this restricted system.

## Step 1. Many neighbors with substantial height

Fix a small constant $\gamma>0$ and another constant $0<\delta<\gamma/4$. At a row of height $h\ge H^\gamma$, choose
$$
 K=h^{1/2}H^{-\delta}
$$
on both sides. For $C$ sufficiently large and $M$ large, $L=\log M\le H^{1/C}$ and $U=\log(LK^2)=O(\log H)$. Thus $J=LK^2\exp(200\sqrt{U\log U})\le h$. Also $J\exp(-12\sqrt{U\log U})\ge hH^{-2\delta}$. Remove just this row and take a satisfying assignment of all others. The reserved sites avoid every possible omitted neighbor from a row of height at most $K$. If at most $\lfloor hH^{-2\delta}\rfloor$ reserved sites touch rows of greater height, remove them too. The proposition would extend the assignment, contradicting minimality. We obtain at least $hH^{-2\delta}$ choices of a cofactor $a$ and a neighbor $q$ with
$$
 a p+\tau=bq,\qquad 1\le a\le h,\quad 1\le b\le h(q),\quad
 h(q)>h^{1/2}H^{-\delta},\quad \tau=\pm1.
$$
Take one choice per such $a$. A fixed $q$ can occur at most twice, since for a fixed sign $a$ is in one class modulo $q>\sqrt M>h$. All these contacts are above $M/2-1$. Already this proves the first term of (1) with room for a constant factor.

## Step 2. Paths with little cancellation

Start at a maximum-height row. At a step let $A_0,B_0$ be the products of the previous outgoing and incoming cofactors, respectively, starting at one. Use at most a fixed number $t$ of steps. Discard edges with
$$
 \gcd(a,B_0)>H^{4\delta}\qquad\text{or}\qquad
 \gcd(b,A_0)>H^{4\delta}.
$$
For each divisor $d>H^{4\delta}$ of $B_0$, at most $h/d$ choices have $d\mid a$. For each such divisor of $A_0$, having $d\mid b$ requires $ap\equiv\pm1\pmod d$, giving at most $2(h/d+1)$ choices, also if $p\mid d$ since then there are none. Integers up to $H^t$ have at most $H^{o(1)}$ divisors for fixed $t$. For example for any fixed $\eta>0$, bound each exponent factor $e+1$ by $r^{\eta e}$ for primes $r\ge 2^{1/\eta}$, allowing a fixed constant for each of the finitely many other primes. Thus if $4\delta<\gamma$ the discard is $o(hH^{-2\delta})$. We can also discard visited vertices. At least $hH^{-3\delta}$ choices remain. Since $(a,b)=1$, the gcd of the two products grows by a factor at most $H^{8\delta}$ per step. Indeed
$$
 \gcd(a A_0,b B_0)\le\gcd(A_0,B_0)\gcd(a,B_0)\gcd(b,A_0)
$$
by taking valuations prime by prime.

## Step 3. Stopping and counting endpoints

It suffices to take $0<\epsilon<1/4$. Choose $t$ with $2^{1-t}<\epsilon/8$, set $\gamma=2^{-t-1}$, then choose $\delta>0$ so small that $4\delta<\gamma$ and $20t\delta<\epsilon/4$. Write
$$
 T=\min(H^2,\sqrt{M/H}),\qquad Z=T H^{-\epsilon/4}.
$$
At each step choose uniformly among the retained edges. Stop as soon as $P=\prod_{i=0}^{k-1}h(p_i)\ge Z$ on the path $p_0,\ldots,p_k$. At step $i$ the height is at least $H^{2^{-i}-2\delta}$, by induction, so all required steps qualify. By step $t$ the log to base $H$ of the product would be at least $2-2^{1-t}-2t\delta>2-\epsilon/4$. Thus the stopping rule always fires and
$$
 Z\le P\le HZ,\qquad
 \Pr(\text{particular stopped path})\le H^{3t\delta}/P .
$$

Some fixed length and some bin $X\le P<2X$ carry total probability $\gg_t1/\log H$, using bins starting at $Z$. There are $\gg_t XH^{-3t\delta}/\log H$ paths in this class. Write $A',B'$ for the final products of $a,b$ on one path. We have $A'\le 2X$ and $B'\le2Xh(p_k)/H\le2X$. Each contact has $ap_i>M/2$, so
$$
 \frac{p_k}{p_0}=\frac{A'}{B'}\prod_{i<k}\left(1+\frac{\tau_i}{a_i p_i}\right)
 =\frac{A'}{B'}(1+O_t(1/M)).
$$
For a fixed endpoint, consider the reciprocals $B'/A'$. They lie in an interval of length $O_t(1/M)$ since $p_0/p_k\le1$. Distinct such fractions are separated by at least $1/(4X^2)$. Each fraction therefore belongs to a list of $O_t(1+X^2/M)$ possibilities. Each admits at most $H^{8t\delta}$ scalings by the gcd bound. Factoring the two resulting products into a fixed number of ordered factors costs $H^{o(1)}$ choices, by the same divisor estimate. Signs and these factors determine the path from $p_0$.

The number of different endpoints is at least
$$
 H^{-11t\delta-o(1)}\frac{X}{1+X^2/M}
 \ \ge\ \tfrac12 H^{-11t\delta-o(1)}\min(Z,M/(HZ)).
$$
Since $T^2\le M/H$, this gives the second term of (1). The argument counts distinct row primes, including when several paths have the same endpoint.

One way to read (1) is that any search for small minimal systems, in this prime-only model, can ignore very long rows once its vertex budget is fixed. The proof does not exclude a large connected component, does not treat arbitrary pins as free input, and does not assert that a minimal obstruction exists in each interval.

## Prime powers and carries

There is a stronger formulation of (1). It covers the prime-power test with $D_{\lfloor\sqrt M\rfloor}\mid E\mid D_M$ and
$$
 E\left(\sum_{n=A}^M x_n/n-z\right)\in\mathbb Z,\qquad D_M z\in\mathbb Z .
$$
It includes $z=1$. If this test is infeasible, increase $E$ by single prime factors while it remains infeasible, staying within the divisors of $D_M$. At termination, every one-digit relaxation is feasible. There must be at least one remaining constraint, since at $E=D_M$ the full interval passes.

Use **one vertex per base** $p$ with $e=v_p(E)<f=v_p(D_M)$, labeled by $P=p^{e+1}$. Its sites are all multiples of $P$ in the span and its height is $M/P$. Two vertices cannot share a site, and higher powers of the same prime are included in the same vertex. Take $H$ to be the maximum of these heights. Bound (1) holds for this graph as well.

Indeed, for the expansion step use a solution at $pE$. All sites with valuation exactly $e+1$ at $p$ can first be set present, since they divide $pE$ by disjointness. To restore the test at $E$, we need the integer $pE(\sum x_n/n-z)$ to be zero modulo $p$. Deleting a reserved site $Pj$ subtracts
$$
 (E/p^e)j^{-1}\pmod p,
$$
a fixed unit times the local weight. The higher strata are unchanged. Thus the same reserve proof forces many contacts to other **base vertices**, even when the touching site belongs to a higher stratum of the neighboring base. If that vertex has label $Q$, the touching site is still $bQ$ with $b\le M/Q$. Counting each choice per sign still works because $P,Q$ are coprime and $Q>\sqrt M$. In the path argument replace the labels $p_i$ by their powers $P_i$ throughout. The gcd exclusions, spacing and reconstruction use only $aP_i+\tau=bP_{i+1}$ and the height bounds, so the proof is unchanged.

The minimality condition here is important. A large bottom stratum may be irrelevant if the top stratum already fails. Requiring feasibility after each one-digit relaxation removes exactly that problem. This formulation bounds the size of a necessary modular obstruction at a specified span. It leaves open both the existence of such an obstruction for all remaining spans and the possibility that the exact sum fails for reasons outside these modular conditions.


# Checking the continuous interval

Here $M$ is the largest denominator. This computation uses the adjacent-prime test directly, separately from the joint-request arguments. Its input file contains 11,819 pairs. The first 10,309 are the original public certificate. All checks concern integers.

## Linking the intervals

For a pair $x,x+1$, exhibit a prime divisor of each passing the elementary test at the upper endpoint $U$. If $10U\le27x$, then every $M$ from $x+1$ to $U$ is impossible by Section 2. Consecutive ranges may overlap. At the final endpoint we can replace $2.7$ by $2.718281<\sum_{j=0}^{10}1/j!<e$.

1. Up to 37, enumerate strictly increasing lists starting at each possible minimum from 2 to 37, adding one or two at each step. Subtract each visited unit fraction using a common denominator $37!$, rejecting equality and stopping negative balances. No equality occurs.
2. For each $38\le M\le277$, mark every multiple through $M$ of each prime passing the test there. Check for two consecutive marked sites strictly above $M/2$. There must be a denominator at most $M/2$, since otherwise the reciprocal sum is bounded by $(M-A+1)/A$, with equality impossible for a list of at least two distinct denominators.
3. The first 1,676 certificate rows give primes $P$ and $Q=2P-1$. Use $x=Q$, $x+1=2P$ and $U=\lfloor27x/10\rfloor$. Each record contains $t,m,w_1,w_2$. Read $P=t$ for $m=0$ and $P=1+t2^m$ otherwise.
4. Each subsequent row is marked E and gives $h,t,m,c,b,w_1,w_2$. Set
$$
 P=1+t2^m,\qquad Q=1+(ct/b)2^m,\qquad x=\min(cP,bQ).
$$
Here $b\mid t$ and $|b-c|=1$, so $bQ-cP=b-c$. Take $U=2^{h+1}-1$. The verifier checks each prime and cofactor test, $x+1$ no larger than the preceding bound plus one, and strict progress. The exponents run from 2202 to 12344. The new entries start with $h=10835$.

The first 19 pairs use trial division. Each remaining odd prime candidate $n$ comes with a witness $w$ giving $w^{(n-1)/2}\equiv-1\pmod n$. For each prime factor $r$ of $n$, the order of $w$ modulo $r$ contains the full power of two dividing $n-1$. The verifier checks that this power plus one exceeds $\sqrt n$, forcing $r>\sqrt n$.

## Two bounds from the final pair

Write $N=2^{12345}$. The last pair has $c=3001$, $b=3000$, and $x=\min(cP,bQ)$. Using the harmonic constant $2.718281$ in the verifier gives
$$
 M>1.032597 N .
$$
This bound uses only integer arithmetic and the elementary inequalities above. Both cofactor tests pass directly with $K=8157$ and $8154$. The earlier optional projection test is unused.

**Refinement using mandatory omissions.** We can further exclude every $M$ from $N$ through $U=\lfloor 1.033630N\rfloor$. Set $r=2.721$. The last pair satisfies $x+1\le N$ and $U\le rx$. It still passes both cofactor tests at $U$, with $K=8165$ and $8162$. The only issue is that $r>e$. To prove $A\le x$ assume the contrary. Then every selected site lies in $(M/r,M]$, whose total reciprocal mass is less than
$$
 \log r+3/M<1.001+3/M .
$$
The first term of the sum is below $3/M$. Bound the others by integration. The log inequality follows from $r<1.001\sum_{i=0}^{10}1/i!$.

For $1\le j\le3000$ take primes $q$ with $M/(rj)<q\le M/j$. Every product $jq$ in this list is forbidden, since $q>M/8163$ and $8163C_{8163}<N$ by exact computation. The products are distinct since $q>3000$. For $y=M/j$ and $z=y/r$ use $8500<\log z<\log y<8558$. The theta estimate of Section 6 gives relative error below $10^{-6}$ here. Partial summation gives
$$
 \sum_{z<q\le y}\frac{\log q}{q}
 =\frac{\vartheta(y)}y-\frac{\vartheta(z)}z
 +\int_z^y\frac{\vartheta(t)}{t^2}\,dt
 \ge (1-10^{-6})\log r-2\cdot10^{-6}>0.99999 .
$$
Thus the lost mass exceeds
$$
 \frac{0.99999}{8558}\sum_{j=1}^{3000}\frac1j
 >\frac{0.99999\cdot8.58}{8558}>0.001002 .
$$
Less than one remains. This proves $A\le x$, so the adjacent omissions at $x,x+1$ give a contradiction. This small improvement uses Dusart's theorem. The script checks only the arithmetic prerequisites.

## Number of terms

If $M\ge2k$, the $j$th denominator stepping down from the largest is at least $M-2j$. Integrating $1/x$ on the unit-radius intervals about these lower bounds gives
$$
 1\le\sum_{j=0}^{k-1}\frac1{M-2j}
 <\frac12\log\left(\frac{M+1}{M-2k+1}\right)
$$
by strict convexity. Hence $k>(1-e^{-2})(M+1)/2$, also true if $M<2k$ by integrality. Using the same Taylor bound gives $k>0.446425N$ directly, and $k>0.446871N$ with the refinement.


# Reproduction and remaining questions

The archive includes the certificates, notes, source and logs. Use Python 3.10 or later with assertions enabled, OpenSSL, C++17, OpenMP and GMP with its C++ bindings. Only the batch search needs AVX-512 IFMA.

## Core checks

Run from the archive root. The first command checks hashes, compiles the verifiers and replays the results. The last two repeat the dyadic checks using Python and OpenSSL.

~~~sh
bash verify.sh
python3 src/replay.py data/prefix.txt 4
python3 src/rolling.py --once
~~~

For just the orientation and deletion certificates, use these Python checks.

~~~sh
python3 src/rank.py
python3 src/flexible.py
python3 src/bitcheck.py
python3 src/deletions.py
python3 src/substitute.py
python3 src/project_deletions.py
~~~

The seven orientation examples at ranks six through twelve and the flexible rank-four example have 4,804 direct assignments, one per clause deletion. A second checker enumerates 24,134,560 direction patterns within individual groups and reproduces the counts by multiplying compatible group totals. The six additional substitutions have 5,051 projected witnesses. The cut regression checks 352,768 orientations of small graphs. The common-row regression checks 4,596,144 orientations on 15,627 labeled cores. The proofs for general graphs are in Section 4.

The offline explorer lets the reader release individual requests. At ranks six through twelve it keeps the initial pins fixed and counts solutions on the central row. The program in `spectrum.py` splits the free sites into halves and matches residues with multiplicity. The rational checks in `constants.py` and `mass.py` are included in the full replay.

## What remains

A minimal obstruction at a given span might be a single pair of impossible adjacent sites. Section 7 instead constrains the size of a minimal system **if** it reaches large heights. Neither alternative has been established for every span. A complete disproof would require an actual unit sum with no gap exceeding two. Satisfiable modular equations alone do not provide one.

The most useful next test is to examine the first obstructions that survive simultaneous propagation in the intermediate range. The protected-site bound suggests tracking both heights and the number of independent contacts. At each row, a successful extension would have to account for every active neighbor, including rows outside the elementary omission set. This is where the present argument stops.

These notes build on [Rosa's modular reductions](https://github.com/davidautentico/erdos_problems_from_jaen/tree/0fac8537183ffabe761860c6490220f8f3581302/problems/287), [Peng's preprint](https://hexagonmath.org/2612.00039v1) and the earlier [computational certificate](https://erdos-287.crispchick8192.chatgpt.site/). The mathematical arguments here are research drafts. Numerical replays check the stated certificates. The general proofs still need independent review.
