# A finite exclusion for Erdős problem 647 using 80 shifts

Fahd Afwallah · 21 December 2026 · AI-assisted computational research

## Claim and scope

Erdős and Selfridge ask whether some integer $n>24$ satisfies

$$
 \max_{1\le m<n}(m+\tau(m))\le n+2,
$$

where $\tau$ counts the positive divisors. Substitution of $m=n-k$ gives $\tau(n-k)\le k+2$ at every integer $1\le k<n$.

**Finite claim.** For every integer $104\cdot10^{21}<n\le200\cdot10^{21}$ there is a $k$ in the following fixed set of 80 integers with $\tau(n-k)>k+2$.

~~~
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 20 21
22 24 26 28 30 32 33 34 35 36 40 42 44 45 48 54 56 60 64 65
68 70 72 80 84 88 90 96 99 108 112 120 130 132 140 144 150 152 160 168
180 184 198 200 220 224 252 260 264 270 280 315 320 336 360 504 540 640 720 1080
~~~

We make no minimality claim. This result uses a finite computation, with source and instructions below. It leaves the existence question open. It does not depend on prior exclusions or the analytic results in this repository.

## 1. Divisor certificates

If $d\mid m$ and $d^2<m$, each divisor $a$ of $d$ gives divisors $a$ and $m/a$ of $m$. The two lists have no overlap since $a\le d<m/d\le m/a$. Hence $\tau(m)\ge 2\tau(d)$. If $p$ is prime, $p\nmid d$, $dp\mid m$ and $(dp)^2<m$, this gives $\tau(m)\ge4\tau(d)$.

The reduction to $M=360360$ is known. Here is our finite check. Starting at $q=1$, assume $q\mid n$ and successively consider
$P=2,4,3,8,5,9,7,11,13$. For each nonzero residue $r\bmod P$ divisible by $\gcd(P,q)$, find $1\le k\le24$ with $k\mid q$, $k\equiv r\bmod P$ and $2\tau(\operatorname{lcm}(k,P))>k+2$. Then $\operatorname{lcm}(k,P)$ divides $n-k$ if $n\equiv r\bmod P$. Its square is at most $(24\cdot13)^2$. This rejects that residue. All 39 checks succeed in baseline.py, so we may replace $q$ by $\operatorname{lcm}(q,P)$ at each step. The final $q$ is $M$.

Thus write $n=Mt$. The inclusive bounds on $t$ are
$288600288600288601$ and $555000555000555000$, obtained by dividing the original endpoints by $M$, flooring both, then adding one only to the lower limit.

## 2. Residues and marks

Set $W=1782960=16\cdot3\cdot5\cdot17\cdot19\cdot23$, $D=MW$, $K=1200$, $B=90000000$. For each $d\mid D$ and each $k\le K$ with $k\ge1$, find all residue classes $r$ modulo $W$ with $Mr\equiv k\bmod d$. These are empty unless $g=\gcd(M,d)$ divides $k$. Otherwise they are obtained by inverting $M/g$ modulo $d/g$, which divides $W$. Two consequences hold for every $t$ in such a class.

* Delete the class if $d^2<10^{22}-K$ and $2\tau(d)>k+2$.
* Mark $k$ in that class if $d\le B$ and $4\tau(d)>k+2$. Then **every** prime $29\le p\le1021$ dividing $Mt-k$ excludes $t$, since $p\nmid D$ and $(1021B)^2<10^{22}-K$.

These strict inequalities suffice throughout the interval. We can safely ignore all other tests. The computation in domain.py leaves 24,789 classes with 14 to 29 marks each. Independently, confirm.cpp tests $\gcd(D,Mr+D-k)$ directly by a table over the divisors of $D$ and compares every entry. The union of marks is exactly the displayed set. The verifier shifts.py checks that using only its members for the gate and class deletions gives the identical surviving classes and that the host and fallback shifts all belong to it.

## 3. Covering the interval

For $l=41$ or $43$ put $S=W\cdot29\cdot31\cdot37\cdot l$. For each class lift it successively by the four indicated primes. A residue $r$ modulo the current period $w$ has exactly $p$ lifts $r+iw$ for $0\le i<p$. Drop precisely those for which $Mt$ equals a mark modulo $p$. For each retained lift $u$ modulo $S$, the first position is $t_0=\mathrm{lo}+((u-\mathrm{lo})\bmod S)$, with the remainder nonnegative. Process the words starting at $t_0+64iS$ for $i\ge0$ up to the inclusive upper bound. Bit $j$ in a word starting at $t$ represents $t+jS$, $0\le j<64$. The final word is masked to the interval. These are disjoint exhaustive lists for every retained class.

For each remaining prime up to 1021 there is a table indexed by $t\bmod p$. Initially bit zero equals one unless $t$ equals $kM^{-1}$ modulo $p$ for a mark $k$. For primes up to 151, double the table span from $m$ to $2m$ by copying the low $m$ bits at offset $mS$ into the next $m$ bits. This is safe in place since only the unchanged low bits are read. Intersect all these masks. Test the set bits individually against the other primes. Thus both orders apply the same prime filters with different arrangements of the bits.

### Arithmetic and limits

The multiplier and its strides use unsigned 64-bit arithmetic. Thread and output indices use 32 bits within the launch limits below. Even the largest padded word start is below $6\cdot10^{17}$ for either traversal. During lifting $uM<10^{18}$. The final multiplication by $M$ and the endpoint divisions use unsigned 128-bit arithmetic. The GPU computes residues by taking the high half of $t\lfloor2^{64}/p\rfloor$. This quotient underestimates $\lfloor t/p\rfloor$ by zero or one, since $t<2^{64}$. One conditional subtraction thus suffices. The host uses ordinary remainder for checking the output against the remaining 159 primes.

Each launch has at most $8192\cdot14\cdot128\cdot64=939524096$ possible bits. The unsigned 32-bit atomic output counter cannot wrap. Exceeding storage for $2^{22}$ results aborts the run. The two per-class checksums are deliberately taken modulo $2^{64}$. They are diagnostics and are never used to reject a candidate.

## 4. Host and exceptional cases

For each returned $t$, loop over $k=2,1,3,4,5,6,8,9,10,12,18,20,24$. Set $m=Mt-k$, $g=\gcd(m,k^3)$ and $q=m/g$. Apply Section 1 with $d=g$, or use the following rule when $4\tau(g)>k+2$.

If $q>2$, $\gcd(g,q)=1$, $q$ is not a square and $2^{q-1}\not\equiv1\bmod q$, then Fermat's little theorem implies $q$ is composite. A nonsquare composite has at least four divisors. Thus $\tau(m)=\tau(g)\tau(q)\ge4\tau(g)>k+2$. Passing a Fermat test never establishes primality here.

The first traversal returned 1,465,551,219 integers after the prime filters. Exactly 22 passed through this host loop. For each of those 22, [four factors](results/factors.json) give an elementary certificate. The four factors are pairwise coprime, exceed one and multiply to $n-k$ for $k\in\{7,11,13\}$. Their 16 subset products are distinct divisors, so $\tau(n-k)\ge16>k+2$. For example,

$$
 151871751135268207243200-7=7\cdot529\cdot2539\cdot16153275032662829.
$$

This proves the finite claim subject to the exhaustive computation. A separate [set of certificates](results/proofs.jsonl) uses small prime powers with the remaining cofactor bounded by elementary divisibility or by the same one-sided Fermat rule. The two methods may find different valid shifts.

## 5. Reproduction and limits

| Last lift prime | Lifts | 64-bit words | Positions before remaining primes | Post-sieve count | CHECK | Seconds |
|---|---:|---:|---:|---:|---:|---:|
| [41](results/r41.txt) | 1,486,548,155 | 2,544,970,441,360 | 162,864,625,301,512 | 1,465,551,219 | 22 | 412.981 |
| [43](results/r43.txt) | 1,616,283,814 | 2,639,391,468,262 | 168,842,124,112,004 | 1,465,551,219 | 22 | 417.709 |

The per-class survivor counts, sums and sums of squares agree on all 24,789 rows, as do the ordered lists of 22 CHECK values. A serial host computation with native remainder matched five production rows and a control row containing Sota's 12775179483099273960720. Both full scans ran on the same RTX 4090.

See [README](README.md) for commands. The per-row columns are residue, lifts, nonempty word slots before applying bit masks, positions, survivors, sum of surviving multipliers and sum of their squares. The last two columns use unsigned wraparound. CHECK records precede their associated rows. END records contain the two bounds in units of $10^{21}$, last lift prime, row count, total lifts, words, positions, survivors and count needing separate checks. An exit status of 4 means these checks are required.

The small audit recomputes the domain by independent methods, tests the 80-shift restriction and checks all exceptional certificates. The second traversal changes both step and bit partition but uses the same program and device. Equal aggregate sums and squares cannot prove equality of two sets. Full verification requires replay of the actual sieve and host tests or an independent exhaustive program. This is a computer-assisted argument relying on the code, GMP, compilers and hardware. There is no Lean verification of the full traversal.

## Predecessors

[Ruiz Hortal, C-150](https://cairn-commons.com/claims/C-150) and [Tomimizu Sota](https://github.com/Sota000-1/erdos-problem-647) report earlier exclusions through $10^{23}$. The 360360 reduction, small-divisor rules, lift and bit-mask strategy and host Fermat tests build on prior work including Sota's R110. [Nicolas Fernando Martini](https://github.com/rolottr/erdos-647-divisor-exclusion) extended the reported interval to $104\cdot10^{21}$ and uses distinct verification traversals. We change the prime powers and marking thresholds, implement the scan afresh, and supply domain audits and two kinds of final certificates for the adjacent interval.
