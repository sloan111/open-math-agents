# Erdős 287 · Prime powers, exact sums and fractional choices

December 24, 2026

# Findings and scope

Let $1<n_1<\cdots<n_k$ be integers with $\sum_i 1/n_i=1$. [Erdős problem 287](https://lefttosolve.com/p/Erdos287.erdos_287) asks whether some successive difference is at least three. The denominators $2,3,6$ show that three would be sharp. I found neither a general proof nor a counterexample.

## What a counterexample would require

Write $m=n_1$, $M=n_k$ and $\Lambda=\operatorname{lcm}(n_1,\dots,n_k)$. The new calculation excludes every maximum through $\lfloor 1.116544\cdot 2^{13475}\rfloor$, regardless of the number of terms. The resulting necessary conditions are
$$
 M>1.116544\cdot 2^{13475},\qquad
 k>0.482718\cdot 2^{13475},\qquad
 \log\Lambda< M/39299 .
$$
The previous bound on $M$ was $1.033630\cdot2^{12345}$. The certificate contains 1,130 additional consecutive dyadic intervals. This multiplies the previous bound by about $1.58\cdot10^{340}$. The new bound for $M$ uses the two prime witnesses on the last interval and their residue tests. The lcm bound also uses an explicit estimate for the number of primes.

## A smaller joint test at large scales

The proposed theorem in Section 3 reduces the number of prime powers that must be handled simultaneously. Let $D(u)$ be the least common multiple of the integers through $u$. Passing the test at $u$ means finding a subset with the prescribed endpoints and gaps whose sum differs from the target by an integer multiple of $1/D(u)$. A larger $u$ makes the test easier. Only powers above the cutoff impose divisibility conditions.

For sufficiently large $M$, I obtain a reduction from $\sqrt M$ to $M^{0.66}$. David Rosa's corresponding cutoff was $M^{0.55}$. A grouping argument using entropy reduces the threshold for arbitrary lists of reciprocal residues from exponent $2/3$ to $1/2$ in the row length, up to subpolynomial factors. The latter exponent is sharp for arbitrary lists. A four-step path count then lets us reach all the required congruence classes by varying only $M^{0.66+o(1)}$ sites. The exponent matches the counting lower bound.

Section 4 gives a finite result throughout the remaining range. For systems on fewer than $2^{1256}$ active prime bases, powers up to $M^{0.90}$ can be dropped. More generally, the proof only needs a count in a specific band of powers after relaxation.

Section 5 proposes a way to approach both ends of the attainable sum interval using a different sieve. The exact-sum conclusions rely on Rosa's research drafts.

## What can go wrong with fractional choices

Section 6 gives an arithmetic example in which the rows can cover each unpinned gap with fractional surplus $1/134$ and attain expected sum one. Any single one of the listed row choices can be fixed before solving fractionally. Consistency on triples exposes a contradiction. All 2,917 selected constraints are essential to integral infeasibility. The offline explorer shows how three omitted root contacts lead to that contradiction for each of eight choices.

These are research results for review. The arithmetic verifiers use exact integers. Neither the calculations nor the proof drafts have been formalized in Lean here. Nothing in the asymptotic reductions supplies a starting point overlapping the finite certificate.



# The continuous exclusion and the lcm

Assume a counterexample. All logarithms are natural. Summing all available reciprocals and comparing with the integral gives $m-1\le M/e$. In the other direction
$$
 \log(M/m)\le\sum_{i<k}\frac{n_{i+1}-n_i}{n_i}<2,
 \qquad m>0.1353M .
$$
Two consecutive missing integers within the span are impossible.

## Prime exclusions

Let $D_j=\operatorname{lcm}(1,\ldots,j)$ and $C_j=\sum_{a\le j}D_j/a$. If $M\le U$, $p$ is prime and $p>C_{\lfloor U/p\rfloor}$, all multiples of $p$ are absent. Indeed $j=\lfloor U/p\rfloor<p$ in the nonempty case. Multiply the identity by $pD_j$ and reduce modulo $p$. Other denominators are units modulo $p$. The sum from multiples is an integer between zero and $C_j$, so it vanishes. This is the elementary test in [Xuyang Peng, Lemma 2.1](https://hexagonmath.org/2612.00039v1).

A certificate row exhibits a pair $x,x+1$ with a forbidden prime divisor on each side. For $x+1\le M\le U$ and $U\le 2.7x$, we have $m-1\le M/e<x$. Both members of the pair are in the span, giving a contradiction.

1. Through 37, enumerate each starting denominator and steps of one or two. Subtract unit fractions using the common denominator $37!$, stopping at negative balances. No zero occurs.
2. For $38\le M\le277$, mark all forbidden multiples from the test above. The checker finds two consecutive marked integers strictly above $M/2$. We have $m\le M/2$ since $1<(M-m+1)/m$ by distinctness and $k\ge2$.
3. The first 1,676 rows give $t,a,w_1,w_2$. Put $P=t$ if $a=0$ and $P=1+t2^a$ otherwise. Set $Q=2P-1$, $x=Q$ and $U=\lfloor27x/10\rfloor$.
4. Each subsequent row marked E gives $h,t,a,c,b,w_1,w_2$. Set
$$
 P=1+t2^a,\quad Q=1+(ct/b)2^a,\quad x=\min(cP,bQ).
$$
Here $b\mid t$ and $bQ-cP=b-c=\pm1$. Take $U=2^{h+1}-1$. The verifier checks both prime tests, $10U\le27x$, the interval join and strict progress. The exponents run from 2202 through 13474, with this session's additions starting at 12345.

The first 19 rows use trial division. For each later prime candidate $n$ the recorded witness $w$ gives $w^{(n-1)/2}\equiv-1\bmod n$. At each prime divisor the order is a multiple of the full power of two in $n-1$. That power plus one exceeds $\sqrt n$, proving primality. There are 12,949 rows and 25,860 modular checks.

## Final pair and optional projection

Write $N=2^{13475}$. The last pair has $c=3624$, $b=3625$. At the elementary endpoint $\lfloor 1.082460N\rfloor$, the same exclusion and $U\le 2.718281x$ suffice. The exponential series through order ten gives $2.718281<e$.

The verifier also allows a stronger test when $C_j\ge p$. A nonempty selected group would give $p v=\sum_{a\ \mathrm{selected}}D_j/a$ with $1\le v\le\lfloor C_j/p\rfloor$. For each of the largest 38 primes $r\in(j/2,j]$ there are just two possible residues for $pv$ modulo $r$, zero and $D_j/r$. With $R$ the product of these primes, the possible residues of $v$ modulo $R$ are subset sums of
$$
 \frac Rr\left(\frac{D_j}{R}p^{-1}\bmod r\right).
$$
Sort the subset sums modulo $R$ of each half of 19 terms. For each first-half value inspect the smallest second-half residue giving a positive sum and the first giving a sum strictly beyond $R$. Also allow $R$ for residue zero. The least positive lift must exceed $\lfloor C_j/p\rfloor$ for this test to certify exclusion. Including this option the checked coefficient is 1.116544. Both primes use this stronger test at the stated endpoint.

## Counting the large primes that can occur

The following estimate applies to every $M\ge N$. Set $r_0=0.1353$. For a prime $p>M/K$ let $v=\lfloor M/p\rfloor$. Bin $v$ in intervals $(l,j]$ ending at the integer parts of $0.76K,0.92K,0.975K,0.994K,K$, starting from zero. If $m>r_0 M$, the selected multiples have cofactors in $[a,j]$, $a=1+\lfloor r_0 l\rfloor$. A prime occurring at least once must divide a positive integer among the subset sums of $D_j/i$ for $a\le i\le j$.

For each prime $r\le j$ let $q$ be its largest power through $j$. Project those sums modulo $q$, removing the unit $D_j/q$. For $i=r^d u$, $r\nmid u$, the contribution is $(q/r^d)u^{-1}\bmod q$. Compute the cardinality $B_r$ by starting with residue zero and taking the union with its translate for each multiple of $r$. By the Chinese remainder theorem the tuple of residues determines the fractional part of the unscaled reciprocal sum. The integer part has at most $2+\lfloor\log_2 j\rfloor$ values, by dyadic grouping. The number of different positive integers is at most
$$
 W(a,j)=(2+\lfloor\log_2 j\rfloor)\prod_{r\le j}B_r -1 ,
$$
where the product is over primes.

Each is at most $K4^K$. Indeed $D_{2n}$ divides $\binom{2n}{n}D_n$, while $D_{2n+1}$ divides $\binom{2n+1}{n}D_{n+1}$ by the factorial valuations. The latter binomial coefficient is at most $2^{2n}$ by the two equal central terms, so induction gives $D_j\le4^j$. Write $d=\lceil\log_2 K\rceil$. Each positive integer counted has at most $\lfloor(2K+d)/(13475-d)\rfloor$ prime factors above $M/K$. Multiplying by the sum of the five $W$ bounds gives a cap $T$ for the number of such primes present. Here are the exact bit lengths.

| Case | $K$ | Five bit lengths of $W$ | Bits of $T$ |
|:---|---:|:---|---:|
| Entire range | 39300 | 10541, 12429, 13053, 13263, 13330 | 13333 |
| Narrow span | 46200 | 12240, 13026, 13269, 13340, 13364 | 13367 |

The first row implies that fewer than $2^{13350}$ consecutive pairs inside the span can have a prime divisor above $M/39300$ on each side. Each such pair needs a selected multiple, and at most $2KT$ pairs can be covered by these multiples.

### Consequence for the least common multiple

Use [Dusart, Theorem 5.2](https://arxiv.org/abs/1002.0442) in the form
$$
 |\vartheta(y)-y|\le 3.965y/\log^2y,\qquad
 \vartheta(y)=\sum_{p\le y}\log p,\qquad y\ge2 .
$$
For $y\ge M/K$ the relative error is below $10^{-6}$. Count primes through $M/K$ once. Higher powers cost at most $\sqrt M\log M$ since their bases are at most $\sqrt M$. The remaining primes cost at most $T\log M$. Thus
$$
 \frac{\log\Lambda}{M}
 \le\frac{1+10^{-6}}{39300}
   +\frac{13475}{2^{6737}}
   +\frac{13475}{2^{13475-13333}}
 <\frac1{39299}.
$$
The two log ratios decrease on this range.

## Lost mass from the exceptional-prime calculation

This is a separate check on the final pair for $N\le M<2N$. Put $r=2.72143096$ and suppose $M\le r x$ but $m>x$. Then $m>M/r$ and $e<r<2.723$. The narrow row in the table uses $r_0=1/2.723$. Use $K=46200$ in this paragraph. All but fewer than $2^{13367}$ primes above $M/K$ have no selected multiple.

For each $1\le j\le K$ take primes in
$$
 z_j=\max(M/K,M/(rj))<p\le y_j=M/j .
$$
Products $jp$ are distinct because $p>\sqrt M$, and all lie in $(M/r,M]$. Write $V=(13475+1)\cdot0.69315>\log M$ and $\epsilon=10^{-6}$. Partial summation of Dusart's bound gives
$$
 \sum_{z_j<p\le y_j}\frac1p\ge
 \frac{(1-\epsilon)\log(y_j/z_j)-2\epsilon}{V}.
$$
Indeed use $\log p\le V$ and integrate $\vartheta(t)/t^2$ together with the two endpoint terms. The bound holds even when the right side is negative.

For $J=\lfloor K/2.723\rfloor=16966$ the log is above one up to $J$. From $J+1$ it equals $\log(K/j)$. The terminal sum with weights $1/j$ is at least the integral from $J+1$ to $K$, namely $\frac12\log^2(K/(J+1))>0.999^2/2$. Consequently the listed products have total mass at least
$$
 \Delta=\frac{(1-\epsilon)(H_J+0.999^2/2)-26\epsilon}{V},
 \qquad H_J=\sum_{i=1}^J 1/i ,
$$
using $H_K<13$. This exceeds 0.0011578314. The verifier uses the unrounded rational lower bound obtained by rounding each term of $H_J$ down in units of $10^{-13}$.

At most $KT$ products can be exceptions, each with reciprocal below $3/M$. The full harmonic sum over $(M/r,M]$ is at most $\log r+3/M$. The script checks by the exponential series that $\log r\le 1+\Delta-2\cdot10^{-14}$ and $(3+3KT)/M<10^{-14}$. Thus the sum available under $m>x$ is below one. So $m\le x$ and the missing pair excludes this range too, subject to the last cofactor tests.

At the final endpoint $U=\lfloor 1.116544N\rfloor$ the two cofactor bounds are 9628 and 9630. Both primes use the projection. The code checks $U\le rx$ as well as the prime witnesses. For this pair, allowing the larger harmonic window leaves the coefficient unchanged. At coefficient $1.116545$, the cofactor bound for $Q$ rises to 9631 and the fixed 38-prime projection no longer certifies exclusion. This is a limit of this calculation only.

## Number of terms

If $M\ge2k$, the $j$th denominator stepping down from the largest is at least $M-2j$. Strict convexity on unit-radius intervals about these lower bounds gives
$$
 1\le\sum_{j=0}^{k-1}\frac1{M-2j}
 <\frac12\log\left(\frac{M+1}{M-2k+1}\right).
$$
Hence $k>(1-e^{-2})(M+1)/2$, also true by integrality for $M<2k$. This gives the stated lower bound on $k$.



# A shorter test for the large prime powers

This section gives a proposed asymptotic theorem. It concerns all rational targets. The passage from one congruence to another is proved here. The further conclusion for **exact sums** invokes [David Rosa's exact lifting theorem](https://github.com/davidautentico/erdos_problems_from_jaen/blob/c4b159d53261e3cbbcaab3d93805460f67f110af/problems/287/proofs/progressions.md). That argument and the extension here deserve independent review.

Let $I=[m,M]\cap\mathbb Z$ with $2\le m\le M/2$. An allowed subset contains both endpoints and misses no two consecutive integers. Write $\sigma$ for its reciprocal sum and $D(u)=\operatorname{lcm}(1,\dots,\lfloor u\rfloor)$. At cutoff $u$ we ask whether some allowed subset satisfies
$$
 D(u)(\sigma-z)\in\mathbb Z.
$$

**Theorem.** For all sufficiently large $M$, uniformly in $m$ and rational $z$, a pass at $u=M^{0.66}$ implies a pass at $u=\sqrt M$. In fact for each $w\in z+D(M^{0.66})^{-1}\mathbb Z$ there is an allowed sum with $D(\sqrt M)(\sigma-w)\in\mathbb Z$. The converse for $w=z$ follows by divisibility.

**Consequence of Rosa's theorem.** Let $S=\sum_{n\in I}1/n$. Fix $\delta>0$ and assume
$$
 \delta M\le m\le0.37M,\qquad S/2+\delta\le w\le S-\delta.
$$
For sufficiently large $M$ in terms of $\delta$, each such $w$ in the coset is attained exactly. Indeed a pass at the square root implies a pass at $M^{0.55}$ for the same $w$, to which Rosa applies. In particular, for $m=\lceil M/3\rceil$ and $w=z=1$, the test at $M^{0.66}$ is necessary and sufficient for an allowed representation once $M$ is sufficiently large. For example one can use $\delta=0.04$ since $S\to\log 3$.

We combine a bound on how many sites can be missing in one row with a count of paths that retains their **final heights**. After two steps, the exceptional rows cannot absorb a fixed fraction of the paths. This lets us use larger divisors on steps three and four than a direct count would allow.

The proof uses the separately centered moments and the freezing idea of Rosa, together with a refinement of Section 7 of our [previous work](https://github.com/sloan111/open-math-agents/tree/0b371d14abb1886a99425fe140b89f65f5a6b7e0/research/erdos287).

## Keeping the exact prime power separate

Put $L=\log M$, $C=D(M^{0.66})$, $B=D(\sqrt M)$. For each prime power $d=p^i$ between $\sqrt M$ (exclusive) and $M$ (inclusive), let $h=M/d$ be its height. Its stratum consists of the sites $dj\in I$ with $p\nmid j$. Distinct strata are disjoint. A hole is an omitted site.

## A square root bound for arbitrary reciprocal lists

**Lemma.** Fix $\eta>0$. For sufficiently large $M$, any list of $N\ge\sqrt h\,M^\eta$ distinct cofactors $j\le h$ coprime to $d$ represents every residue modulo $d$ by subset sums of $j^{-1}$. The subset can be required to be nonempty.

A direct estimate using independent bits measures the sum of squared phases and typically needs a guarantee on the scale $h^{2/3}M^\eta$. Instead we group some of the bits in blocks. We only try to improve one frequency at a time.

For $0<u<d$, write $v_j$ for a centered integer representative of $u j^{-1}\bmod d$. At most $\sqrt h\,M^{o(1)}$ indices have $|v_j|/d<h^{-1/2}$. Indeed $j$ divides the nonzero integer $u+kd=jv_j$ with $|k|\le1+\sqrt h$. Each such integer has size $O(M^2)$ and hence $M^{o(1)}$ positive divisors. This estimate is uniform in $u$.

As long as at least half the list remains, for any such $u$ choose a nonempty unused block of at most $\lceil\sqrt h/4\rceil$ terms whose sum $b$ of modular inverses satisfies
$$
 \|ub/d\|\ge1/4,
$$
where the norm is distance to the nearest integer. Use one term if possible. Otherwise accumulate phases $v_j/d$ of the same sign, each of magnitude at least $h^{-1/2}$, until the sum first reaches magnitude $1/4$. It stays below $1/2$. There are enough terms of one sign since $N/\sqrt h\ge M^\eta$.

Start a round with the point mass at zero on $\mathbb Z/d\mathbb Z$. While its current probability law $P$ has a nonzero frequency with
$$
 |\widehat P(u)|=\left|\sum_{a\bmod d}P(a)e^{2\pi iua/d}\right|\ge1/2,
$$
choose a fresh block for that frequency and include the entire block with an independent fair bit. This changes $P$ to $(P+Q)/2$ where $Q(a)=P(a-b)$. Then
$$
 \|P-Q\|_1\ge|\widehat P(u)|\,|1-e^{2\pi iub/d}|\ge1/\sqrt2 .
$$
The entropy $\mathcal H(P)=-\sum P(a)\log P(a)$ increases by at least $1/16$. Indeed, with $0\log 0=0$,
$$
 \mathcal H((P+Q)/2)-\mathcal H(P)
 \ge\frac14\sum_{P(a)+Q(a)>0}\frac{(P(a)-Q(a))^2}{P(a)+Q(a)}
 \ge\frac18\|P-Q\|_1^2 .
$$
The first inequality uses $\mathcal H(P)=\mathcal H(Q)$ and $(1+t)\log(1+t)+(1-t)\log(1-t)\ge t^2$ for $|t|\le1$, by differentiation. The second is Cauchy–Schwarz.

Entropy is at most $\log d$, so each round takes at most $16\log d$ blocks. Run $\lceil 2\log_2 d\rceil$ independent rounds on disjoint terms. Their combined cost is $O(\sqrt h\,L^2)<N/2$, validating availability at every step. Convolving their output laws leaves all nonconstant Fourier coefficients of magnitude at most $d^{-2}$. Fourier inversion gives every residue positive probability. Including one further unused term in every outcome translates this full support and makes every subset nonempty.

**Sharpness of the exponent.** For growing $h$ the candidate interval $h/2<j<3h/4$ contains at least $h/10$ indices prime to the prime power $d$. Average over all $1\le u<d$. For each $j$ the least positive representative of $uj^{-1}$ is uniform on $1,\ldots,d-1$. Some $u$ therefore gives at least $\lfloor\sqrt h/20\rfloor$ indices with representatives at most $d/\sqrt h$, since $d>h$. Choose exactly that many. Any nonempty sum of their representatives lies strictly between zero and $d$. Thus the list has no nonempty zero sum, and does not cover all residues either, since the multiplied sums stay below $d/2$ while some multiple of $u$ modulo $d$ is at least $d/2$. This concerns arbitrary lists. It does not assert that such a list of holes occurs in a counterexample.

## Freezing the rows that lack available sites

Take an inclusion-maximal allowed solution at $C$. In every stratum the number of holes is at most $\sqrt h\,M^{o(1)}$ uniformly. A nonempty zero subset modulo $d$ could be restored without affecting the test, since all its cofactors divide $C$ and are prime to $p$. Every site outside all strata divides $B$ and is present by maximality.

Call $d>M^{0.66}$ old. Among old strata, freeze all those of height less than $M^{0.0002}$. Repeatedly freeze any other old stratum with fewer than $h/L^5$ clear candidates. Candidates have $h/2<j<3h/4$ and $p\nmid j$. Clear means that neither neighbor is a hole of a frozen stratum. All frozen holes are taken from the original maximal solution. Freeze individual strata only. We will be able to reproduce each changed old stratum's contribution modulo its entire $d$, which removes the need to freeze higher powers together.

For a frozen stratum of polynomial height above the initial threshold, at most $h/L^5$ candidates can escape contact with the final frozen holes. Our goal is to show that **every** new stratum, $\sqrt M<d\le M^{0.66}$, has at least $h/L^5$ clear candidates at termination.

## Counting exceptional progressions

Here are the details of the moment estimate used below. This version needs no restriction on the large prime factors of $j$. For fixed $0<y<x<1/2$, put $R=M^y$. Consider all powers $d$ under consideration of height $h\ge M^x$. We want at least $h/L^4$ distinct candidates for which
$$
 s\mid dj-1,\quad t\mid dj+1,\qquad
 R<s\le2R,\quad 2R<t\le4R
$$
with $s,t$ primes. If $2y<x$ this always holds for large $M$, by counting one class modulo $st$, excluding the base prime from the pools and excluding its multiples in the class. The prime number theorem gives $\gg h/L^2$ representations, each $j$ counted a bounded number of times by the size of $s,t$.

For any fixed positive integer $k$ the **sum of the heights of the exceptions** is at most
$$
 M^{1-e+o(1)},\qquad e=\min\{kx,\,1+(k-1)x-4ky\}. \tag{1}
$$
We give the proof to specify the uniformity used in the last two steps. Group $Y\le h<1.05Y$ starting at $M^x$. Use $0.55Y<j<0.70Y$. If $p\le L^{10}$ remove its multiples and work separately for each such prime. Otherwise keep the full list $J$ for now. When $Y>R^2 L^2$ the direct count works. Otherwise for independent uniform residues of a variable $d$ at all pool primes, let $f_{st}$ count the representations for that pair on $J$. It is bounded by $O(L^2)$. Its mean is $(1+o(1))|J|/(st)$. Conditional on either residue being fixed the mean is zero at the zero residue, and $(1+o(1))|J|/(st)$ at every other residue. This follows by counting a single class in $J$, since $Y/R$ grows polynomially. Excluding multiples of the other pool prime costs at most $O(1+Y/(st))$ indices in that class.

Subtract both one-variable conditional means from $f_{st}$ and add the mean back, obtaining $g_{st}$. Put $G=\sum_{s,t}g_{st}$. A prime power $d$ has at most one zero pool residue, so if the desired conclusion fails then $|G(d)|\gg Y/L^2$. Indeed there are boundedly many representations per $j$, and at most $O(Y/L^{10}+1)$ indices to remove at a larger base prime.

The independent moment $\mathbb E|G|^{2k}$ is at most $Y^k L^{O_k(1)}$. For each product of $2k$ factors use the bipartite multigraph of its prime pairs. A vertex of degree one kills the term by separate centering. Otherwise there are $v\le2k$ vertices and $c\le v/2$ connected components. Bound the factors outside a spanning forest by $O(L^2)$ apiece. Integrate out leaves of the forest using $\mathbb E(|g_{st}|\mid d_s)\ll Y/R^2$, and the same bound on the other side, from the conditional estimates. Including the $O_k(R^v)$ labellings gives at most
$$
 L^{O_k(1)}R^v(Y/R^2)^{v-c}\le L^{O_k(1)}Y^{v/2},
$$
since $Y/R^2\le L^2$. This proves the moment estimate.

Expand $G^k$ in additive characters and combine equal frequencies. Their denominators are at most $(8R^2)^k$, so their circular spacing is at least $(8R^2)^{-2k}$. By the Chinese remainder theorem and Parseval the sum of squared coefficients equals the independent moment. The dual large sieve gives
$$
 \sum_{d\le M/Y}|G(d)|^{2k}\ll L^{O_k(1)}(M/Y+R^{4k})Y^k .
$$
One can simply expand the square, bounding geometric sums by reciprocal spacing from the diagonal and using the harmonic series for each row. Divide by $(c_1Y/L^2)^{2k}$ for a suitable constant $c_1>0$, multiply by $O(Y)$ and sum over bins and base cases to get (1).

## Savings on the frozen part

Write $T(x)$ for the sum of the heights of frozen strata with $h\ge M^x$. A saving $s(x)$ means $T(x)\le M^{1-s(x)+o(1)}$. Zero works initially by the harmonic series. If $x>0.0002$ and $0<y<x$, the recurrence is
$$
 s(x)=\min\{kx,\ 1+(k-1)x-4ky,\ s(y)+y/2\} \tag{2}
$$
in the sense that the right side is an available saving. Indeed outside (1) at least $h/(2L^4)$ candidates are next to frozen holes, by the freezing condition. For a contact $dj\pm1=b d'$ with $d'$ the exact frozen power, the pool prime on that side divides $b$ unless it is the base of $d'$. In the latter case, **we must discard the contact**. For each pool prime $r$ this can happen only if $r^2\mid dj\pm1$, since $r\le4R<\sqrt M$. Counting classes modulo $r^2$ in the full candidate interval costs $O(h/R+R)=o(h/L^5)$ sites in total, uniformly for $h\ge M^x$. Hence we can charge $\gg h/L^4$ different candidates to holes in strata of height at least $M^y$. Each hole receives at most two charges across all strata. The bound on holes gives at most $M^{-y/2+o(1)} T(y)$ such holes, proving (2).

We can start with $s(x_*)=k_*x_*$ whenever $x_*>0.0002$, $(4k_*+1)x_*\le1$ and $1\le k_*\le1500$. Split $[x_*-\epsilon,x_*]$ into 3,000 equal steps, with $\epsilon>0$ sufficiently small. Start from zero and apply (2) at each step with $k=k_*$. The first two terms are at least $k_*(x_*-\epsilon)$ and each increment can be $(x_*-\epsilon)/2$ up to that ceiling. Let $\epsilon\downarrow0$ after taking the upper limit in $M$.

The rational calculation in the archive gives
$$
 D_0=0.04674,\quad F_0=0.03025,\qquad
 s(D_0)\ge0.340,\quad s(F_0)\ge0.3281. \tag{3}
$$
Here is a short specification. Start with either target pair $(x,t)$. Take $k=\lceil t/x\rceil$. If $(4k+1)x\le1$, stop. Otherwise take the largest multiple $y$ of $10^{-8}$ strictly below $x$ and at most $(1+(k-1)x-t)/(4k)$. Replace $(x,t)$ by $(y,t-y/2)$.

The first calculation has 34 steps and ends at $(x_*,k_*)=(0.00168716,147)$. The second has 99 steps and ends at $(0.00022537,1109)$. Applying (2) in reverse gives the savings $68000013/200000000$ and $16405001/50000000$. The exact computation is in `src/paths.py` and its output in `logs/paths.txt`.

## A path bound that retains the last height

Suppose a new stratum has fewer than $h/L^5$ clear candidates. Call it the root. Its height is at least $M^a$, where
$$
 a=0.340,\qquad b_0=0.16999,\qquad c_0=0.08499.
$$
From a blocked candidate of $d_i$ follow a contact
$$
 u_i d_i+\tau_i=v_i d_{i+1},\qquad \tau_i=\pm1
$$
to a frozen hole. Use one choice per outgoing cofactor. The first step has $\gg h_0/L^4$ choices with $h_1\ge M^{b_0}$, the second $\gg h_1/L^4$ with $h_2\ge M^{c_0}$ by direct counting, since $2b_0<a$ and $2c_0<b_0$. Here $h_i=M/d_i$. As in (2), exclude the contacts with a squared pool prime. On the third and fourth steps we seek $h_3\ge M^{D_0}$ and $h_4\ge M^{F_0}$. For these, the family of exceptions at the preceding step has total height at most $M^{1-e_i+o(1)}$ by (1), with
$$
 \begin{aligned}
 e_2&=\min(5c_0,1+4c_0-20D_0)=0.40516,\\
 e_3&=\min(8D_0,1+7D_0-32F_0)=0.35918 .
 \end{aligned}
$$
Outside those families we have $\gg h_i/L^4$ choices as in (2).

We first justify how to count endpoints of these paths. At each step, for previous cofactor products $U,V$, discard choices for which $(u_i,V)$ or $(v_i,U)$ exceeds $M^{o(1)}$, with the exponent chosen to tend to zero sufficiently slowly. Indeed for any divisor $r$ of $V$ there are at most $h_i/r$ choices with $r\mid u_i$. For $r\mid U$, the condition $r\mid v_i$ implies $d_i u_i\equiv\pm1\bmod r$, costing at most $2(h_i/r+1)$ possibilities. Both products are bounded by $M^3$, so taking the threshold to be $L^{10}$ times the largest divisor count through $M^3$ suffices. This loses $o(h_i/L^4)$ choices. Since $(u_i,v_i)=1$, the gcd of the final two products is $M^{o(1)}$ after at most four steps.

Choose uniformly at each step among surviving possibilities. In a dyadic bin for each height, set $x_i=\log_M h_i$ using the bin's lower endpoint, with $x_0$ now denoting the root exponent, and $P=x_0+\cdots+x_{n-1}$ for length $n$. Bin errors are $o(1)$. Any individual path has probability at most $M^{-P+o(1)}$. For paths from this root to a fixed endpoint,
$$
 \frac VU=\frac{d_0}{d_n}\prod_{i<n}\left(1+\frac{\tau_i}{u_i d_i}\right)
 =\frac{h_n}{h_0}(1+O(1/M)).
$$
Since $U\le M^{P+o(1)}$, distinct fractions are spaced by at least $M^{-2P-o(1)}$. The interval containing them has length $O(M^{x_n-x_0-1})$. Each reduced fraction permits at most $M^{o(1)}$ scalings by the gcd restriction. Factoring each product into at most four ordered factors and choosing signs costs another $M^{o(1)}$ possibilities, and determines the path. Consequently for any endpoint family with total height $\le M^{1-s+o(1)}$, the probability in those bins is at most
$$
 M^{1-s-P-x_n+o(1)}+M^{P-x_0-s+o(1)}. \tag{4}
$$
Only $O(L^4)$ bins occur. In particular a fixed negative margin in both exponents makes such paths negligible.

## Four steps suffice

Use $g=0.323$. For each $1\le n\le3$ stop if $x_1+\dots+x_n\ge g$. We may use actual heights in this decision, with $o(1)$ errors. All these endpoints are frozen and have height at least $M^{D_0}$. In (4) take $s=0.340$. The two exponents are at most $1-s-a-g=-0.003$ and $g-s=-0.017$ up to $o(1)$, since the previous partial sum was below $g$. Thus stopping early has probability $o(1)$.

After two or three steps also stop at an exceptional endpoint for the next step. In (4) use $s=e_2$ or $e_3$ respectively. The first exponents are bounded, up to $o(1)$, by
$$
 1-e_2-a-b_0-c_0=-0.00014,\qquad
 1-e_3-a-b_0-c_0-D_0=-0.00090 .
$$
The second exponents are at most $g-e_i+o(1)$, also strictly negative. Thus with probability $1-o(1)$ we take the fourth step.

But then (4) with $s=0.3281$ from (3) gives exponents at most
$$
 1-s-a-b_0-c_0-D_0-F_0=-0.00007,\qquad g-s=-0.0051
$$
up to $o(1)$. Such paths also have probability $o(1)$, a contradiction.

## Restoring the congruences

Every unfrozen stratum, old or new, now has at least $h/L^5$ clear candidates. Flag each clear candidate independently with probability $1/10$ and keep the flags with neither neighbor flagged. Within a single stratum the retention events are independent since sites are more than two apart. Each probability is at least $0.081$. Chernoff's inequality and a union bound over at most $M$ strata give disjoint, mutually nonadjacent reserves of at least $h/L^6$ sites per unfrozen stratum. Here $h\ge M^{0.0002}$. This many weights cover every residue modulo the full $d$ by the square root lemma. No reserve touches a frozen hole or an endpoint.

Restore every hole of the unfrozen strata. First, for each unfrozen old stratum, delete a subset of its reserve to reproduce its original sum of omitted $1/j$ modulo $d$. The change to the reciprocal sum has denominator dividing $B$, because each cofactor divides $B$ and is coprime to $d$. All new strata were initially full by maximality at $C$, since each site there divides $C$. Thus we still have $C(\sigma-w)$ integral.

Finally run through the new powers in decreasing order. If the current multiplier is $F$, its $p$-part at $d=p^i$ is exactly $d$. Deleting $dj$ changes $F(\sigma-w)$ by $-(F/d)j^{-1}$ modulo $p$, as $j\mid B$ and $p\nmid j$. Use this reserve to make the integer divisible by $p$, then divide $F$ by $p$. This ends at $B$ and preserves the gap and endpoint constraints throughout. This proves the theorem.

## How many sites have to vary?

There is a quantitative consequence for the congruence problem. Given one pass at $C$, all $C/B$ distinct classes of $w$ modulo $1/B$ in the theorem can be attained by varying a common set of at most
$$
 M^{0.66+o(1)}
$$
sites. This exponent is optimal. Moreover, the sums can all be chosen within $M^{-0.0002+o(1)}$ of the largest allowed sum passing at $C$.

To see the extra saving, consider any one of the reserves of size at least $h/L^6$. Put
$$
 T=\max_{1\le n\le 2M^2}\tau(n),\qquad \rho=1/(T L^9),
$$
where $\tau$ counts divisors. Thus $T=M^{o(1)}$. At every nonzero frequency there are at most $O((1+h\rho)T)=o(h/L^6)$ phases of magnitude below $\rho$, by the same integer count as in the lemma. This uses $h\ge M^{0.0002}$. Repeat the entropy argument with blocks of size at most $\lceil 1/(4\rho)\rceil$. The union of all the blocks uses $O(TL^{11})=M^{o(1)}$ sites per reserve and covers every residue modulo $d$. The blocks depend on the reserve, independently of the target residue.

Start from a maximum-sum pass at $C$. Freeze and restore as above. The repairs on the old rows are the same for every $w$ because they reproduce the original residues. They delete at most $M^{0.9998+o(1)}$ sites, since all unfrozen rows have $d\le M^{0.9998}$. Restoring holes can only increase the sum. The remaining choices, on the new rows, are confined to the small sets of block sites for $d\le M^{0.66}$. Their union gives the asserted common set. All deletions occur above $M/2$, so the total downward change is at most $M^{-0.0002+o(1)}$. Every resulting sum still passes at $C$, so none can exceed the starting maximum. The diameter between the resulting sums is at most $M^{-0.34+o(1)}$ since only the new sites vary.

Conversely, if $r$ sites can vary, at most $2^r$ classes are possible. The prime number theorem gives
$$
 r\ \ge\ \log_2(C/B)=(1+o(1))\,M^{0.66}/\log 2 .
$$
This argument concerns congruences. The sums in the narrow interval need only represent each class modulo $1/B$, and need not equal the proposed targets.

The use of sufficiently large $M$ is essential to the proof. It supplies no numerical start and does not prove that the test at $M^{0.66}$ fails for the target one. The latter implication, or an example that passes in a range where exact lifting is effective, remains out of reach.



# A finite bound on the number of interacting primes

This section applies **everywhere above the finite certificate**. It uses the entropy argument of Section 3 with explicit constants. It counts the prime bases in a particular intermediate range. The asymptotic theorem in Section 3 has no restriction on this count.

Let $M\ge2^{13000}$, $L=\log M$, $2\le m\le M/2$ and $B=D(\sqrt M)$. For $B\mid E\mid D(M)$, passing at $E$ means that some allowed subset has $E(\sigma-z)$ integral. A base $q$ has an active constraint if
$$
 Q_q=q^{1+v_q(E)}\le M .
$$
Its sites are the multiples of $Q_q$, and its height is $M/Q_q$. Each $Q_q>\sqrt M$, so sites of distinct bases are disjoint. Increasing $E$ by a factor of $q$ relaxes the congruence by one digit.

**Finite theorem.** Let $1/2<\alpha\le0.90$ and put $F=\operatorname{lcm}(E,D(M^\alpha))$. Write $Q_q(F)=q^{1+v_q(F)}$. Suppose a pass exists at $F$ and none at $E$. Take any passing assignment at $F$ and fill all sites whose denominators divide $F$.

Then there is a prime power $d\mid F$, $d\nmid E$, with $\sqrt M<d\le M^\alpha$, such that, writing $h=M/d$, more than $h/(160000L^2)$ different bases $q$ have
$$
 M^\alpha<Q_q(F)<100M/\sqrt h
$$
and a missing multiple of $Q_q(F)$ next to a multiple of $d$ in this assignment.

**Consequence.** Passing at $F$ and passing at $E$ are equivalent whenever
$$
 \#\{q\text{ prime}: M^\alpha<Q_q(F)<100M^{(1+\alpha)/2}\}
 \ \le\ \frac{M^{1-\alpha}}{160000L^2} .
$$
Indeed $h\ge M^{1-\alpha}$. In particular for $\alpha=0.90$ the relevant band is $(M^{0.90},100M^{0.95})$. The permitted count exceeds $2^{1256}$ by monotonicity and $\log 2<0.69315$.

Any system with fewer than $2^{1256}$ active prime bases can therefore drop the digits at powers through $M^{0.90}$. This also works for much larger systems if sufficiently few bases remain in the indicated band after relaxation. No limit is needed on the number of bases that disappear entirely, or those that remain above the band. A single pair of impossible neighbors at very large primes is still possible.

## Two explicit list bounds

For any $d>\sqrt M$ as above, the following conditions on a list of distinct cofactors $j\le h$ coprime to $d$ suffice for full subset coverage modulo $d$ by $j^{-1}$.

| Minimum height | Sufficient list size | Phase threshold $\rho$ |
|:---|:---|:---|
| $M^{0.10}$ | $h^{0.94}$ | $h^{-0.91}$ |
| $M^{0.34}$ | $h^{0.61}$ | $h^{-0.603}$ |

First, for all positive integers $n$,
$$
 \tau(n)\le e^{91}n^{0.078}.
$$
Raise the factorwise bound to the power 500. The product, over primes $r<8192$, of $\max_{0\le i\le32}(i+1)^{500}/r^{39i}$ is less than $2^{65600}<e^{45500}$ by integer arithmetic. The ratio of successive terms is decreasing, and $(34/33)^{500}<2^{39}$. Larger primes give maximum one because $2^{500}<8192^{39}$. The archive verifies this small product exactly.

Write $h\ge M^a$, $\rho=h^{-b}$ and let $h^c$ be the required size. For each frequency $0<u<d$, the small phases in Section 3 give $jv_j=u+kd$ of absolute size below $M\rho$. There are at most $3h\rho$ such integers since $h\rho>1000$. Hence the number of small phases is at most
$$
 3 h\rho\,e^{91}(M\rho)^{0.078}<0.21h^c.
$$
Indeed after dividing by $h^c$ the upper bound is $3\exp(91+\mu L)$ with $\mu=0.078+a(1-1.078b-c)$. In the two rows $\mu=-0.014098,-0.01041156$, and $L>9000$.

Use at most $16L$ blocks per round, at most $2.89L$ rounds, and at most $\lceil 1/(4\rho)\rceil\le0.255/\rho$ terms per block. The combined cost is at most
$$
 12L^2 h^b<0.49 h^c
$$
in both cases. This follows at $L=9000$ and the ratio decreases thereafter. At every step more than $0.30h^c$ terms are unused with large phase, hence enough of one sign to form the block. The entropy proof applies unchanged. The numerical inequalities here and below are checked with rational bounds for exponentials in `src/constants.py`.

## Forcing many different neighbors

Start from the filled witness at $F$. For each $d=p^i$ dividing $F$ but not $E$ consider only **even** sites $dj$ with $h/2<j<3h/4$ and $p\nmid j$. These sites are present since $j\mid B$. Call them clear if both neighbors are present. Sites in the different lists are disjoint by exact valuation and $d>\sqrt M$.

Some list has fewer than $h^{0.94}$ clear sites. Otherwise process the powers $d$ in decreasing order. With current multiplier $G$, use the first list bound to delete a subset of the clear sites and make $G(\sigma-z)$ divisible by $p$. The change per deletion modulo $p$ is $-(G/d)j^{-1}$, with $G/d$ a unit, since $v_p(G)=i$. Replace $G$ by $G/p$. All deletions are even and interior, so the lists work simultaneously. This gives a pass at $E$, a contradiction. Fix a deficient list.

Set $R=\sqrt h/100$. We count candidates $j$ with
$$
 s\mid dj-1,\qquad t\mid dj+1
$$
for primes $R<s\le2R$, $2R<t\le4R$, both distinct from $p$. There are at least $3R/(4L)$ and $R/L$ primes in the respective pools. Indeed $\log R>L/21>400$. Dusart's bound from Section 2 gives relative error below $0.001$ in $\vartheta$ at the three endpoints. Subtract at most $L$ for the excluded prime and use $\log r\le L$ for each prime counted.

For odd $p$ require even $j$ and exclude $p\mid j$. For $p=2$ require odd $j$. In either case the two prime conditions with the specified parity give one class modulo $2st$. The count after exclusion is at least $h/(12st)-2\ge h/(13st)$ since $st\le h/1250$. This gives at least $h/(160L^2)$ representations by $st\le8R^2$. Each neighbor has at most 20 prime factors above $R$ since $R^{21}>M$. Hence there are at least $h/(64000L^2)$ distinct indices.

Discard indices where a prime from the pools has its square dividing either neighbor. Counting classes for both signs costs at most $8R(h/R^2+1)\le16h/R$. More than $h/(70000L^2)$ indices remain. Removing the clear ones leaves more than $h/(80000L^2)$, since $h^{0.06}\ge e^{0.006L}$.

Each of these sites has a missing neighbor $y$. Its denominator does not divide $F$, so some $Q_q(F)$ divides $y$, with $q\ne p$ as $y\equiv\pm1\bmod p$. The corresponding pool prime divides $y/Q_q(F)$. Indeed it is smaller than $\sqrt M$ and its square does not divide $y$, so it cannot be $q$. Thus $M/Q_q(F)>R$. A given $q$ can occur at most once per sign since $d$ is invertible modulo $Q_q(F)$ and $h<Q_q(F)$. This proves the finite theorem.

This calculation does not force even one missing pair in an arbitrary interval. It shows that a contradiction which first appears at a lower power would have to involve a large set of other constraints, even when those constraints are allowed to coordinate.


# Approaching the extreme sums

This section proposes a strengthening of the endpoint estimate in [Rosa, *Blocking a progression*, Section 9](https://github.com/davidautentico/erdos_problems_from_jaen/blob/c4b159d53261e3cbbcaab3d93805460f67f110af/problems/287/proofs/progressions.md). It uses the proofs in that draft, including its earlier supporting lemmas. We give the changes to the proof here. The estimate should be read with that dependency in mind. The previous section's congruence theorem and the finite computations are separate.

Let $L=\log M$. For a sufficiently small absolute $\lambda>0$ put $U=\exp(\lambda\sqrt L)$ and $C=D(M^{0.66})$. Fix $\delta>0$ and $\delta M\le m\le0.37M$. Prescribe the bits at all sites divisible by a prime power above $M/U^{1200}$. Suppose at least one allowed assignment with those bits satisfies $C(\sigma-z)\in\mathbb Z$. Let $s_-,s_+$ be the minimum and maximum allowed sums with those bits fixed, **ignoring the congruence**.

**Proposed extension.** For sufficiently large $M$ every point of
$$
 \left(z+C^{-1}\mathbb Z\right)\cap
 [s_-+U^{-5},s_+-U^{-5}]
$$
is attained with the prescribed bits. The margin is $\exp(-5\lambda\sqrt{\log M})$ compared with $(\log M)^{-5a}$ for arbitrary fixed $a$ in the earlier result. These are asymptotic comparisons with no numerical starting point.

First, the congruence proof in Section 3 can retain all the prescribed bits. Choose the inclusion-maximal solution subject to them. The hole bound can fail on prescribed strata, but their heights are below $M^{0.0002}$ for large $M$. They are frozen initially. Every use of the hole bound in (2) and its seed iteration is above this threshold. New strata are unprescribed. Consequently for each proposed target $w$ we can first pass the test at $D(M^{0.55})$ for that $w$ keeping the prescribed bits.

It remains to increase $U$ in the proof of Rosa's Section 9. Two quantitative issues arise. There are far more lists to protect in the initial dilation and far more possible indices in a partially blocked stratum. In both cases we sieve on **one interval of primes larger than all the possible cofactors**. Such primes cannot divide a blocked neighbor having a very large prime factor. This avoids paying for the number of tuples of cofactors.

## Scale choices and the parts of the lifting argument used

Choose a sufficiently large fixed $A$ first, put
$$
 K=U^A,\qquad t=\log K=\kappa\sqrt L,\qquad \lambda=\kappa/A,
$$
and take $\kappa$ sufficiently small after fixing $A$. Thus $L\le U$, $U^b=M^{o(1)}$ for every fixed $b$, and $\log K\gg\log L$. We detail the dependencies to avoid inferring uniformity from a theorem for fixed powers of $L$.

* In Rosa's Sections 2–5 and 9, use the two rich factors in $(U^{30},U^{40}]$, freeze prescribed strata first and use the clear-list threshold $H/U^5$ and retained size $\lceil H/U^6\rceil$ at height $H$. The [long-list proof](https://github.com/davidautentico/erdos_problems_from_jaen/blob/c4b159d53261e3cbbcaab3d93805460f67f110af/problems/287/proofs/cutoffs.md#very-long-lists) counts $O(L)$ possible column factors per integer and $O(\log U)$ bands. Its energy lower bound $H/U^{86}$ dominates $L$ already at $H\ge U^{120}$. All polynomial estimates in $M$ retain their exponents since $U^{O(1)}=M^{o(1)}$.
* For clarity, in the exceptional progression estimates with height threshold $X$, take $X\ge U^{C_0}$ with $C_0$ large and fixed, so all the fixed exponents $\beta<1$ used there satisfy $X^\beta>U^{1200}$ and $X^{1-\beta}\ge U^{201}$. In a class modulo one pool prime there is then room to count the rich indices by pairs and triples, using the reciprocal prime sum $\log(4/3)+o(1)$. At heights $Y\ge X^{2\beta}U^{200}$ the two-prime progression works directly. Below this range, each summand in the separately centered moment is $O(U^{200})$, and its one-variable absolute conditional mean is $O(Y/X^{2\beta})$. The moment cost is a fixed power of $U$ for every fixed moment order. Indices lost to a base prime above $U^{10}$ or to repeated neighbor factors remain negligible. Thus the exception bound in Rosa's (1) holds with $U^{O(1)}$ instead of $L^{O(1)}$.
* Write $T_*(X)$ for total frozen height at heights at least $X$ in **that** proof, which freezes higher powers together. Its estimates for fixed powers of $M$ in Section 4 are unchanged, including the saving $7a/6$ at $M^a$ for $0<a\le0.24$ and the single-progression step. Its small-scale bound is
$$
 T_*(X)\ll M U^C X^{-160},\qquad X\le M^{1/2000},
$$
where in this display only $C$ denotes a fixed exponent. Indeed the moment order 200 and $\beta=0.9995$ cost fixed powers of $U$. The charge to relevant holes at heights in $[X^\beta,X^{1.2}]$ still saves $X^{0.15}$ because the ratio in the divisor count is $O(L^{3/2}X^{0.6+0.225-\beta})=o(1)$. Larger heights are charged to $T_*(X^{1.2})$ or use the ordinary divisor bound past $M^{1/2000}$. Thus the supremum argument has multiplier $O(U^4 X^{-0.07}+U^4 X^{-32})$ above $U^{C_0}$. Below this use the trivial $O(M)$ estimate, enlarging the fixed loss. Choose $A>1200$ large enough to absorb these losses wherever required below.

## The initial dilation with growing lists

Use Section 6 of Rosa with $K_0=K$, $N=\lceil K^{40}\rceil$, $T_0=K^9$, $K_{i+1}=K_i^2$. The estimates for the nested dilations use $K=M^{o(1)}$, $O(\log L)$ levels and the prime reciprocal sums in $(K_i^{40},K_i^{41}]$, uniformly bounded away from zero. In particular a given dilation $w_i$ has probability $O(L^{C_1}K_i^{41}/M)$. The probability that a site of this construction at stage $i$ touches a frozen hole of height at least $K_i$ is, after the union over all stages and sites, at most
$$
 O\left(L^{C_1} U^C\sum_i K_i^{-78}\right)=o(1).
$$
Here each site index excludes at most $2T_*(K_i)$ dilations. Proper powers above $M/K^{100}$ cost $o(1)$ even over all $N$ starting indices by the bound $O(\sqrt M L K^{100})$ on their multiples.

We must protect the initial sites against **primes** above $M/K^{100}$. As in the cited construction condition on all factors of $w_0=a\ell$ except for the last prime $\ell$. Its interval has length comparable to $M/(Na)$ and $\ell>M^{0.37}$, with $\gg M/(NaL)$ prime choices. For $h$ distinct candidates $n_j$ and fixed signs, if each
$$
 a\ell n_j\pm1
$$
has such a prime divisor, none can have a prime divisor between $K^{101}$ and $Z=\exp(L/(1000h))$. Here $h=1,40$ or $\lceil20t\rceil$. The sieving interval is nonempty for small enough $\kappa$. The $h$ forbidden roots in $\ell$ are nonzero and distinct, because $n_j\le N$ are distinct and $2N<K^{101}$. Omit prime divisors of $a$.

Apply the arithmetic large sieve to the integer interval of choices for $\ell$, with limit $M^{0.1}$. Sieve also the class zero for $\ell$ itself at all primes through $Z$, including the smaller primes. At most half of the denominator Euler product is lost by truncation. Indeed the expected log modulus under the normalized squarefree weights is at most
$$
 (h+1)\sum_{p\le Z}\frac{\log p}{p}\le (h+1)(\log Z+O(1))<0.01L
$$
for large $M$. Markov's inequality applies. The full product is at least a constant times
$$
 \log Z\,\left(\frac{\log Z}{101t}\right)^h\exp(-o(h)).
$$
This uses Mertens' product, or the prime reciprocal sum on the extra interval, and $\sum_{p\mid a,\ p>K^{101}}1/p\le O(L/K^{101})$. The square of the sieve limit is smaller than the length of the interval. After division by the prime count and inclusion of $2^h$ signs, the probability is at most
$$
 O(h)\left(\frac{3\cdot 101000\, h t}{L}\right)^h . \tag{5}
$$
In particular this is $O(L^{-h/2})$ for fixed $h$. For $h=\lceil20t\rceil$ choose $\kappa$ so small that the parenthesis is less than $e^{-2}$. Then it is $o(K^{-20})$ including the prefactor.

We use [Rosa's initial lists](https://github.com/davidautentico/erdos_problems_from_jaen/blob/c4b159d53261e3cbbcaab3d93805460f67f110af/problems/287/proofs/mandatory.md#1-a-common-dilation-for-the-initial-levels) with these changes.

1. The $O((\log N)^{0.65})$ starting sites need $h=1$ each. Their total failure probability tends to zero since $0.65/2<1/2$.
2. Through levels $q\le L^2$ use 40 candidates per list. The number of lists is $O(L^3)$ by the $O(\sqrt q)$ bound per level. The fixed-size construction and (5) suffice.
3. Above $L^2$ use $\lceil20t\rceil$ candidates for each residue or width slot. These levels exceed $100\log N$. In [the product construction, Section 4](https://github.com/davidautentico/erdos_problems_from_jaen/blob/c4b159d53261e3cbbcaab3d93805460f67f110af/problems/287/proofs/switches.md) discarding all residues with fewer than $h$ representatives costs at most $hq=O(q^{1.25})=o(q^{1.7}/\log^2q)$ products. For the small base primes in the Siegel–Walfisz step, even fixing one prime leaves $\gg q^{0.85}/(\log q)^7$ choices in each required nonzero class for base primes up to $(\log q)^6$. This exceeds $h$ and permits the bounded-prime repetition rule. There are enough products for the $O(h\sqrt q)$ extra assignments. The total number of lists is $O(K^{13.5})$, which (5) handles.

This gives all required protected choices simultaneously. The step and width supplied by the initial construction are unchanged.

## Counting additional frozen strata

We give the other sieve modification explicitly. Strata of height at least $K$ cost $O(M/U^{10})$ by the tail bound. For a selection with $U^{1200}\le H<K$, a fixed positive fraction of the candidates are rich before blocking. This follows by counting pairs and triples of rich prime divisors of $j$ in $H/2<j<3H/4$, discarding the base prime and its multiples. Since $\log(4/3)<1$, the second binomial moment minus three times the third gives a positive lower bound. So $\gg H$ candidates touch already frozen holes. Holes at heights at least $K$ can pay twice for contacts. The multiples of proper powers above $M/K$ number $O(K\sqrt M L)$ and are similarly negligible.

For the remaining selections in a bin $Y\le H<2Y$, one sign has at least $cY$ indices $j\le2Y$ for which $dj\pm1$ has a prime above $M/K$, for some fixed $c>0$ independent of $\kappa$. For fixed distinct $j$ these conditions exclude distinct classes of $d$ at primes in $(K^2,K^D]$, where $D>2$ is fixed. Indeed $2Y\le 2K$ and the cofactor is below $K$.

Take $r=\lceil t\rceil$ ordered distinct indices, with the same sign. Sieve $d\le M/Y$ with limit $M^{0.1}$. The expected log modulus is at most $r(Dt+O(1))$. Choose $D$ so large that $12/(cD)<e^{-20}$, then take $\kappa$ small enough that this expectation is below $0.01L$. The full product is at least $(D/3)^r$ by the prime reciprocal sum, so the count per tuple is $O((M/Y)(3/D)^r)$. Each offending $d$ supplies at least $(cY/2)^r$ tuples among at most $2(2Y)^r$. The total height cost per bin is $O(M e^{-20t})$. Summing over $O(L)$ bins and accounting for higher powers by a factor of two proves the required $O(M/U^{10})$ bound. The order of choices is legitimate because all the fixed exponents, $c$ and $D$ precede the choice of $\kappa$.

## Finishing the extension

Sections 7–9 of *Blocking a progression* now apply with the new scales. The rectangle construction only needs $K\gg L$ and the same consecutive squarings. The higher levels use at least $H/U^5$ available rich sites, with $H\ge U^{1200}$. When $H<K^{100}$ the initial construction already avoids their neighbors. Otherwise $2N=o(H/U^5)$. The probability of losing the required reserve after independent flagging is exponentially small in $H/U^5$, enough for a union bound. The width and cost comparisons still hold since all fixed powers of $U$ are $M^{o(1)}$. The initial and medium ranges use at most a fixed power of $M$ below one in sites, and the high levels cost $O_\delta(M/U^6)$ by disjointness and the reserve size. All endpoints of the prepared deletion interval are $O_\delta(U^{-6})$, and its width exceeds $1/(\delta M)$.

Restoring all unprescribed sites gives the maximum without the congruence. Freezing the extra strata costs $O_\delta(U^{-10})$ in mass. Take any minimizer without the congruence and its unprescribed omissions, leaving out sites in or next to the additional frozen strata or the prepared sites. The loss of deletion mass is $O_\delta(U^{-6})$. These omissions can be used on the final grid individually since their weights are below the prepared width and they respect all prescribed holes. This gives the claimed margin.

**Consequence without prescribed bits.** Among allowed assignments passing at $C$ take the true minimum and maximum sums. Every point of their coset between those two extrema by at least $U^{-5}$ on both sides is attained. Indeed apply the result to the prescribed patterns of the two optimizers. For either pattern the unconditioned endpoints are $S/2+o(1)$ and $S+o(1)$ where $S$ is the whole interval sum. The prescribed sites are $o(M)$ by the reciprocal prime sum above $M/U^{1200}$ and the proper-power count. To approach the lower endpoint take one parity and restore prescribed inclusions, removing prescribed holes and restoring their neighbors as needed, with the endpoints included. The lower bound follows by pairing consecutive sites. Both resulting interior intervals contain $3S/4$ for large $M$, so their union suffices. Here $3S/4$ is only a real comparison value.

The argument cannot be extrapolated to $K=M^\alpha$ with fixed $\alpha>0$. For instance, (5) needs $ht/L$ small while the number of lists calls for large $h$. Nor does the congruence determine on which side of one its extremal sums lie.



# An exact separation between pair and triple tests

**Finite result.** Inside $[330000,1000000]$ there is a selected system of 1,442 genuine prime equations with right side zero and 1,475 genuine adjacency clauses with the following properties.

* The system has no integral solution. Removing **any single clause or any single equation** makes it integrally feasible. Every equation uses **all** multiples of its prime in this interval, including the sites without any selected clause.
* There are distributions on the individual row solutions whose two inclusion probabilities sum to at least $1+1/134$ on every one of the 220 clauses remaining after 1,255 initial pins. The improvement $1/134$ over one is optimal. The pinned clauses each have coverage one.
* There are consistent probability distributions on every pair of rows. Every choice in a certain nonempty list at each row can even be fixed individually, after which the fractional problem still passes. Any two listed choices with consistent labels extend to a choice with consistent labels at any third row.
* Consistent probability distributions on triples of rows are impossible. This holds even when every arithmetically legal row pattern is admitted.

All the positive fractional results can accommodate both endpoints and the exact **expected** reciprocal sum one. We can also impose every adjacency involving a site outside the selected rows. Between sites of the selected rows, 230 other adjacencies are deliberately left out. For example, two adjacent impossible sites on auxiliary rows could by themselves settle the full instance. The example tests the power of local reasoning and lies inside the previously excluded range.

## What the test means

For each selected prime $p>M^{0.55}$ with $M=10^6$ require
$$
 \sum_{m\le jp\le M} x_{jp}/j=0\pmod p,\qquad m=330000.
$$
The $x$ are inclusion bits. These equations follow separately from any unit sum on this interval by multiplying it by $p$ and reducing modulo $p$. The sites of different rows are disjoint. A clause on adjacent $x,y$ asks for at least one of the two sites to be included.

In the fractional test each row has a probability distribution on its whole set of legal bit patterns. Write $P(x)$ for the inclusion probability of a site. A clause asks for $P(x)+P(y)\ge1$. A consistent family through order $t$ gives joint distributions on every set of at most $t$ rows with common marginals on overlaps. Each joint distribution must satisfy every selected clause internal to those rows with probability one. Order two implies the fractional test. The converse works for a single clause between a pair by coupling the two absence events disjointly. Below we specify why our mixtures work even if clauses share rows.

## Reading the certificate

The included file `data/cnf3-1000000.json` records site numbers. Each row entry gives a type, labels, contact sites and pins. Each pin is accompanied by an adjacent site that is individually impossible on an auxiliary prime row. Several pins may use the same auxiliary row, which can always choose its empty pattern. Removing these pinned clauses leaves the following structure.

| Type | Rows | Property checked after imposing pins |
|:---|---:|:---|
| R, one per variable | 3 | Either contact alone is possible. Both together are impossible. |
| W, a relay | 196 | An input and any output are incompatible. The input alone is possible, and all outputs together are possible. |
| C, one per binary word | 8 | All three contacts together are impossible. Any two are possible. |

At an R row label the two contacts $(i,0)$ and $(i,1)$ where $i\in\{1,2,3\}$, numbered from zero in the file. A W row has a clause between its input and an earlier output or root contact with a specified label. All its outputs inherit the same label. A missing parent therefore forces every output missing. At a C row for word $w$, the three contacts have clauses to parent sites labelled $(i,w_i)$. Omitting the $i$th contact forces its parent present and so forces $(i,w_i)$ present at the root.

For example the first root prime is $21013$. Its contacts are $399247$ and $966598$, at cofactors 19 and 46. The relay starting at $399248$ has output $723637$. Consequently selecting $723637$ requires $399247$ via the incompatibility in that relay and the gap at $399247,399248$.

Each root omits at least one contact. Choose an omitted bit at each root. The resulting word has a C row whose three parents must be absent. Its three contacts must all be present, a contradiction. Conversely, removing any one C row together with its incident edges leaves a solution of the stated core and pin constraints. Use at each root the bit opposite the removed word, copy it through the relays, and omit a contact of each remaining C row at a place where that word differs from the removed word.

## Fractional solutions with strict slack

Let the surplus $\epsilon$ be the minimum of $P(x)+P(y)-1$ over the 220 core edges. A relay's output probability is at most its parent's probability minus $\epsilon$ by the row incompatibility. The probability that a C contact is missing is bounded by its root probability less $\epsilon$ times the length of its route, including the final edge. With $D_w$ the sum of the three lengths, this implies
$$
 1\le\sum_i P(i,w_i)-\epsilon D_w .
$$

| Word | Lengths | Total |
|:---|:---|---:|
| 000 | 23, 14, 5 | 42 |
| 001 | 14, 14, 12 | 40 |
| 010 | 22, 23, 17 | 62 |
| 011 | 6, 11, 6 | 23 |
| 100 | 8, 12, 18 | 38 |
| 101 | 26, 30, 16 | 72 |
| 110 | 15, 9, 4 | 28 |
| 111 | 6, 9, 11 | 26 |

The two complementary words $010,101$ use both contacts at each root, so $2\le 3-134\epsilon$. This gives the upper bound even with unrestricted mixtures.

For equality use units of $1/134$. Give the bit-one contacts weights $69,65,68$ respectively, and the bit-zero contacts their complements. At a relay take the joint output state one unit less often than the parent is present, and use the input state for the balance. At each C row distribute 134 units among the three single-omission states, with capacities given by the corresponding root weights minus their route lengths. These capacities are positive and sum to at least 134 by direct substitution. Each of the eight inequalities holds. The verifier checks the full patterns at both ends of each edge. In the displayed construction 214 edges attain the minimum and six have more slack.

There is just one edge per pair of interacting core rows, as each relay has one earlier parent and the parents of a C row come from distinct variables. Auxiliary rows are deterministic. Pair couplings therefore exist as described above. Mixtures preserving these inequalities automatically pass any bound obtained by nonnegative linear combinations of valid single-row inequalities and the indicated fractional gaps.

## What survives fixing a single row

Use two states at each root, the input and simultaneous-output states at every W row, and the three single-omission states at every C row. These are specific genuine patterns recovered by the verifier. Label each pattern by one assertion of the form $X_i=b$. A root uses its selected bit. A relay uses its inherited label for the output state and its opposite for the input state. A C row uses the label of the contact omitted.

Any pair of patterns with noncontradictory labels satisfies the clauses between them. Any two such assertions can be extended to an assertion at **any** other row. A variable row has both values and a C row can use an unassigned coordinate. This proves the support statement, with deterministic auxiliaries having no assertion.

Now fix one such pattern, hence at most one bit. Use this fixed bit deterministically and the two other bits with marginal probabilities one half. At each C row use a contact agreeing with the fixed bit if available, otherwise split omissions equally over the two free bits. At a fixed C row use the prescribed omission. This is a fractional solution respecting the fixed state, hence admits pair couplings. The choices made for different fixed states need not be consistent with one another.

## Why distributions on triples fail

This proof uses all legal patterns, without restricting to the lists just constructed. Suppose consistent laws through triples exist. Conditional on any one row event of positive probability, the other rows have consistent laws through pairs, so their conditional probabilities obey the gap inequalities. Include the conditioning row itself by using its conditioned joint laws. In particular, along every route the probability of a C omission is bounded by the corresponding root probability. This also holds without conditioning.

In any such fractional solution where one root lacks a particular bit with certainty, the other two roots must each give probability $1/2$ to both contacts. Indeed, for the four words using the unavailable bit, the two remaining probabilities must sum to at least one for every binary pair. The smaller probability in each of those rows is at most $1/2$, forcing equality. For each of these four words the two corresponding C omission probabilities must be exactly $1/2$ each, with the third zero.

Condition on an exact state of any root. It always lacks at least one bit. Thus unconditionally each other root is unbiased, and by varying the conditioning root every root is unbiased. Fix a word $w$ and distinct indices $i,j$. Write $A$ for the absence of bit $w_i$ at root $i$, and $B_j$ for the omission of contact $j$ at the word row. Conditioning on $A$ gives
$$
 \Pr(A\cap B_j)=\Pr(A)/2=1/4 .
$$
Conditioning instead on $B_j$ forces the corresponding root $j$ contact with certainty by the route inequalities. The other bit there is unavailable, so $\Pr(A\mid B_j)=1/2$. Consistency now forces $\Pr(B_j)=1/2$ for each $j$.

But a word row cannot omit two contacts with positive probability. Conditioning on this joint event at that single row would force two definite root bits, contradicting the unbiasedness of the second root given that the first has one unavailable bit. Hence the sum of the three omission probabilities is at most one, contradicting $3/2$. This proves the separation.

## Accommodating expected mass one

All 10,654 sites in the selected rows have been accounted for in this construction. Keep every other site. The mass of the latter alone is at least $1.0910322939$ by rounding each reciprocal down in units of $10^{-10}$. At the other extreme remove every site $x=m+1,m+3,\dots<M$ for which $x-1,x,x+1$ are all outside the selected rows. These 321,159 removals are mutually nonadjacent, have fixed present neighbors, and leave both endpoints untouched. Even counting every selected-row site as present, rounding the original reciprocals up and removals down gives a remaining mass at most $0.5773687810$.

Mix these two choices independently of the given fractional row laws. Linear interpolation reaches expected mass exactly one without changing any core coverage probability. Every adjacency involving a site outside the rows is covered, even pointwise. This establishes a limitation of fractional mass bounds on a selected subsystem. It does not produce a subset of mass one or address the unselected prime equations.

## Every individual constraint is essential

The archive gives 1,475 full assignments, one per deleted clause. Each violates just that clause and satisfies every selected modular equation. The outside sites may all be included. For each release the program tries the eight root settings, propagating along the relays. If the released clause supplied a pin, it recomputes a full pattern for that row without this pin. At a relay this permits the input and the first output together. This small search succeeds for every release, including all 1,255 pins.

Every one of the 1,442 equations touches a selected clause. Drop that equation, take the witness for deleting one incident clause, and set all sites of the dropped row present. This repairs the clause. The others remain satisfied and disjointness preserves every other equation. Thus the selected system is minimal under deletion of any one of its 2,917 constraints. This assertion concerns integral feasibility of those constraints alone. The expected mass calculation above does not imply exact mass for the witnesses.

## Verification

Run `python3 src/verify_network.py data/cnf3-1000000.json`. The verifier reconstructs each prime by trial division, uses integer numerators with a common denominator for the entire row and computes all possible residues by cyclic shifts. It recovers actual witnesses by going backwards through the subset calculation. It also checks all 422 single-row conditionings. A separate program, `src/deletions.py`, reconstructs the rows by sieving, reads the stored bit patterns, and checks the unique violated clause and all 2,126,950 modular equations across the witnesses.



# Verification and remaining work

The included archive contains notes, checks, certificate data, discovery code and logs. Run the following commands in the unpacked directory with Python 3.10 or newer, C++17, GMP with C++ bindings and OpenMP. Keep assertions enabled. The full replay involves thousands of modular exponentiations.

~~~sh
sha256sum -c SHA256SUMS
python3 src/paths.py
python3 src/constants.py
python3 src/verify_network.py data/cnf3-1000000.json
python3 src/deletions.py
g++ -O3 -fopenmp -std=c++17 src/parallel.cpp -lgmpxx -lgmp -o verify
OMP_NUM_THREADS=4 ./verify data/final.txt 13475 1116544
python3 src/endpoint.py data/final.txt 1116544
python3 src/interval.py
python3 src/crosscheck.py
~~~

The C++ replay gives the coefficient 1.116544 without any distribution theorem for primes. The interval script adds the exceptional-prime and mass checks with Dusart's inequality as an input. The cross-check recomputes both counts using the full common denominator and compares their digests. The path and constants scripts check numerical inequalities. The general proof still needs review. The arithmetic example has an independent verifier that reconstructs the row patterns from the certificate.

For a second check of all dyadic intervals using Python and the OpenSSL library, run the command below. This one omits the extra fraction of the last interval.

~~~sh
python3 src/replay.py data/final.txt 4
~~~

The checks during this session were split into stages, with file equality or a digest checked at each join. The command above is simpler for independent reproduction. The AVX-512 instructions in the prime search are unnecessary for verification.

## Provenance and limits

The finite work extends [our public mirror](https://github.com/sloan111/open-math-agents/tree/0b371d14abb1886a99425fe140b89f65f5a6b7e0/research/erdos287). It uses the large-prime observation in [Peng's preprint](https://hexagonmath.org/2612.00039v1). That preprint's explicit asymptotic bound is still far beyond this certificate. The new arithmetic example is motivated by [Rosa's simultaneous requests](https://github.com/davidautentico/erdos_problems_from_jaen/blob/c4b159d53261e3cbbcaab3d93805460f67f110af/problems/287/proofs/forbidden.md), [his fractional obstruction](https://github.com/davidautentico/erdos_problems_from_jaen/blob/c4b159d53261e3cbbcaab3d93805460f67f110af/problems/287/proofs/residue-components.md) and the independent Lean project's work on [joint constraints](https://github.com/mmayasaurus/erdos-287-lean/commit/e124e8c38ac825bd6b642510721eaa9f3347d0de) and [fractional accounting](https://github.com/mmayasaurus/erdos-287-lean/commit/b8e649570ee540df1d4152e184a8a25d0714e1e2).

The best next test is to apply the conditional probability argument of Section 6 to arbitrary branched chains of implications. The example uses only that an output cannot coexist with its input. Searching for these exclusions first may reveal small contradictory sets of clauses without computing all triple distributions. A uniform proof would still have to force such a configuration, or another contradiction, in every remaining span.

For the exact lifting proposal, the most useful independent check is whether the initial list construction and the two uses of the arithmetic sieve retain the stated uniformity. Even if that holds, the existence of a passing assignment at one is unresolved. No new external submission was made as part of this research session.

