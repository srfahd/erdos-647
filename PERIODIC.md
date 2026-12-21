# How many actual violations remain among all small-divisor survivors?

**Alternative argument.** [Foundation-0, Endpoint.md](https://github.com/Foundation-0/math0/blob/ca16aab2febb907aac79e873262db78d5e55801a/studies/erdos-open-progress/erdos-647/sieve/Endpoint.md) gives a stronger survivor lower bound on $(X,2X]$ for a stronger smooth-divisor test, reaching $U\le c\sqrt T$. Combined with [AP.md](https://github.com/Foundation-0/math0/blob/ca16aab2febb907aac79e873262db78d5e55801a/studies/erdos-open-progress/erdos-647/sieve/AP.md) it also gives a relative comparison there after reducing $c$. The argument below treats arbitrary translates in a smaller range. We include it to explain the limitation of small-divisor filters.

Here we address the comparison raised in [Ruiz Hortal, survey, §5, p. 24](https://www.alphaxiv.org/abs/2612.erdos-divisor-function-partial-results).
Our cutoff is smaller than the critical scale in [Ruiz Hortal, *The cost of detecting divisor barriers by congruences*, §§1, 2, 5–7](https://www.alphaxiv.org/abs/2612.divisor-barriers-congruence-tests). That paper constructs subfamilies with genuine failures and studies the first genuine success in a subfamily.
We borrow the periodic test, label exposure and stopped congruence expansion ideas. The point here is a **relative** bound with the entire set of survivors as denominator. The proof does not assume either paper's theorems.

Let $T=\log X$, $U=\log Z\to\infty$, $Z$ an integer, $U^3=o(T)$. Let $I$ be any interval of $X$ consecutive integers contained in $(Z^2+2Z,\infty)$. Write
$$
 B_Z(v)=\#\{d\le Z:d\mid v,\ d\ge1\},\qquad
 S=\{n\in I:2B_Z(n-k)\le k+2\quad (1\le k\le 2Z)\}.
$$
Every genuine solution in $I$ lies in $S$, by pairing complementary divisors. Tests beyond $2Z$ are automatic for this truncated count.

**Proposition.** We have
$$
 |S|\ge X\exp(-O(U(\log U)^2)).
$$
Consequently among all $n\in S$, apart from a fraction $O(e^{-c\sqrt T})$, at least $c\sqrt T$ distinct shifts in the band of [the moving-band theorem](BANDS.md) with $D=\sqrt T,a=2$ have $\tau(n-j)>2j$. The same relative estimate applies after weakening any periodic tests, e.g. by subtracting one on the square congruence. Indeed $U(\log U)^2=o(\sqrt T)$, so division of the absolute exceptional estimate by the lower bound suffices.

## 1. Small and medium primes

Fix a large constant $A$ and put $R=\lceil U\rceil$, $r=\lfloor R/2\rfloor$, $K=\lceil A U^3\rceil$. For each $p\le 2K$ let $b_p$ be least with $p^{b_p}>K^4$ and let $M=\prod_{p\le 2K}p^{b_p}$. Then $\log M=O(K)=o(T)$ by the prime number theorem.
Start with independent uniform prime-adic residues at $p\le Z$ (only finitely many digits will be read). Impose
$$
 n\equiv0\pmod {p^{b_p}}\ (p\le R),\qquad
 n\bmod p\notin[1,r]\ (R<p\le 2K).
$$
These restrictions have probability at least $\exp(-O(U\log U))$, by summing $b_p\log p$ and $2r/p$, respectively. Call the resulting law $\mathbb P$. A class $b$ modulo $M$ is called a base. All permitted bases are equiprobable.

For $1\le k\le K$ let $C_k$ be the divisor count of the part of $n-k$ supported on primes up to $2K$, with valuations capped at $b_p$. With probability $1-o(1)$ no cap is reached at any such $k$, by a union bound $O(K^2/K^4)$ for $p>R$, and because $p^{b_p}>K$ for $p\le R$. For $k\le r$, $C_k=\tau(k)$.

We record the averaging estimates used below. Set $Q=\prod_{p\le R}p^{b_p}$. For a positive integer $l$ supported on primes up to $Z$ and $g=(l,Q)$,
$$
 \mathbb P(l\mid n-k)\le \mathbf{1}_{g\mid k}\frac{g}{l}\prod_{p\mid l,\ R<p\le 2K}(1-r/p)^{-1}.
$$
This follows prime by prime, including powers above the base caps. For each fixed $m=1,2$ and $y\le Z$,
$$
 \sum_{d_1,\ldots,d_m}\frac{1}{l}
  \prod_{p\mid l,\ R<p\le 2K}(1-r/p)^{-1}
  \prod_{p\mid l,\ p>2K}(1-K/p)^{-1}
 \ll (\log(2y))^{2^m-1},\qquad l=\operatorname{lcm}(d_1,\ldots,d_m),
 \tag{1}
$$
where each $d_i$ ranges over all integers with prime factors at most $y$.
The local factor is $1+(2^m-1)/p+O((1+r\mathbf{1}_{R<p\le2K}+K\mathbf{1}_{p>2K})/p^2)$, by grouping exponent vectors by their maximum. The error terms have bounded sum, so (1) follows from Mertens' product estimate. In particular,
$$
 \mathbb E\sum_{r<k\le K} C_k^2/k^2\ll (\log K)^3/r=o(1),\qquad
 \mathbb E\sum_{k\le K} C_k/k\ll (\log K)^2.
$$
Indeed expand into pairs or singles of divisors, take $y=2K$, and use
$\sum_{k>r,\ g\mid k}k^{-2}\ll1/(rg)$ and $\sum_{k\le K,\ g\mid k}k^{-1}\ll \log(2K)/g$.

For a base $b$ write $P_b(l,k)=\mathbb P(\{l\mid n-k\}\,\vert\, n\bmod M=b)$. Define
$$
 J_b=4\sum_{K<k\le 2Z}\frac{1}{k^2}\sum_{d,e\le Z}
 P_b([d,e],k)\prod_{p\mid[d,e],\ p>2K}(1-K/p)^{-1},
$$
where $[d,e]$ is the least common multiple. Again (1) gives $\mathbb E_b J_b\ll U^3/K$. Choose $A$ so large that by Markov's inequality at least half the permitted bases satisfy all the following conditions for large $X$:
no cap is reached, $2C_k\le k+2$ throughout the prefix $k\le K$, $\sum_{k\le K} C_k/k\ll(\log K)^2$, and $J_b\le 1/2$. For $k\le r$ we used $2\tau(k)\le k+2$.

## 2. Passing the prefix

Fix any one of these bases. At each $2K<p\le Z$ a hit on label $k\le K$ means $n\equiv k\pmod p$, with a double hit if $p^2\mid n-k$. Different labels cannot be hit by the same prime. Let $F$ be the event that on each label there is no double hit and
$$
 2 C_k 2^{h_k}\le k+2,
$$
where $h_k$ is its number of hits. This suffices for the first $K$ periodic tests.

Expose entire labels successively. Given the exact hit data of all previously exposed labels, different primes remain independent. Each new label has hit probabilities bounded by $1/(p-K)$, double conditional on a hit with probability $1/p$. Thus its conditional failure probability is at most that of independent trials with those upper probabilities, say $f_k$. Its success probability is at least the chance of no hits, so $1-f_k\gg 1/U$, by Mertens and $\sum_{p>2K} K/p^2=O(1)$. Moreover,
$$
 \sum_{k\le K}f_k\le K\sum_{p>2K}\frac1{p(p-K)}
   +\sum_{k\le K}\frac{2C_k}{k}\prod_{2K<p\le Z}(1+1/(p-K))
 \ll U\log K=H.
$$
Here $H=U\log K$ and the product is $\ll U/\log K$ by Mertens. It follows that
$$
 P:=\Pr(F\mid b)\ge\prod_{k\le K}(1-f_k)\ge\exp(-O(H\log U)).
$$
For any imposed $l\mid n-k$, write $F'$ for the prefix event omitting all primes $p\mid l$, $p>2K$. Neither $F'$ nor $F$ reads any digits beyond the base for $p\le 2K$. Thus
$$
 \Pr(F,\ l\mid n-k\,\vert\,b)\le P_b(l,k)\Pr(F'\mid b)
 \le P_b(l,k) P\prod_{p\mid l,\ p>2K}(1-K/p)^{-1}.
 \tag{2}
$$
The second inequality follows by requiring the omitted primes to miss all labels. A union bound with $4 B_Z(n-k)^2/k^2$ for the tail failure indicator now loses at most $PJ_b\le P/2$.

## 3. Integer transfer

We justify replacement of the prime model by an actual interval, for the prefix and every prefix intersected with $l\mid n-k$, $l\le Z^2$ with all prime factors at most $Z$. The exact count in base $b$ is $X/M$ times the model probability given $b$, up to
$$
 O((X/M)e^{-cH\log K}+X^{o(1)}),
 \tag{3}
$$
where $c$ may be taken arbitrarily large with constants adjusted accordingly. In particular (3) may be summed over at most $O(Z^3)$ tail terms from (2) with total error $o(P X/M)$.

Take compatible imposed data (or no data). They specify one residue modulo $[l,M]$, and conditional on them the unforced large primes $p\nmid l$, $p>2K$ retain their original laws. At primes dividing $l$ with only the first digit fixed, split into the possible second digits if needed. This costs a factor at most $l$ in the number of cases. The forced primes affect at most $2U/\log(2K)$ labels. On all other labels the failure bound $f_k$ is unchanged. Therefore the sum of the worst conditional failure bounds, with 1 on affected labels, is at most $C H$ in each case.

Apply the upper and lower Bonferroni inequalities to the absence of failing labels up to two consecutive orders $m,m-1$, with $m$ even of order $C' H\log K$. For each subset of labels the joint failure probability is at most the product of those bounds, by sequential exposure. Thus their order-$m$ sum is at most $(e C H/m)^m$ in the model. This is $O(e^{-cH\log K})$ for each fixed $c$ as $X$ grows. There are at most $\exp(O(m\log K))$ terms.

We next show that each joint event involving at most $m$ labels has an integer transfer with relative-to-class-size additive error $O(e^{-C''m\log K})$ in addition to absolute $X^{o(1)}$ rounding error, where $C''$ can be arbitrarily large. For the unforced large primes, regard a hit of any of the selected labels as a single observation with its label and double status. Write $h$ for the total number of observations. The joint event is some $\{0,1\}$-valued function of this set of observations. By subset inversion its value on the set $Y$ is
$$
 f(Y)=\sum_{B\subseteq Y} c_B,\qquad c_B=\sum_{A\subseteq B}(-1)^{|B|-|A|} f(A).
$$
Here each $B$ has at most one observation from any given prime, so each subset is possible. In particular $|c_B|\le 2^{|B|}$. Truncate just before order $t=\lceil C_1m\log K\rceil$. For $h<t$ the truncation is exact. For $h\ge t$ the pointwise error is at most $2\cdot3^t\binom ht$, using $\binom hj\le\binom ht\binom tj$ for $j\le t$. Its displayed majorant has model mean at most
$$
 2\left(3e\sum_{2K<p\le Z}m/p\,/t\right)^t\ll e^{-C''m\log K}
$$
for $C_1$ sufficiently large. This follows by independence across primes and Mertens' estimate. Both truncation and majorant expand into sums of single congruence indicators of total absolute coefficient norm $\exp(O(t\log Z))=X^{o(1)}$. Indeed each of the $t$ or fewer observations chooses a prime up to $Z$ and one of at most $Z^2$ residues modulo its square. Each term in the specified class of forced data has rounding error at most one by the Chinese remainder theorem. Applying this also to the majorant proves the joint event estimate. Summing over the Bonferroni terms and the split residues gives (3), since $m\log K=O(U(\log U)^3)$ and $t\log Z=o(T)$.

Thus each good base contributes at least $P X/(3M)$ survivors, for sufficiently large $X$. Their number of bases is at least $M\exp(-O(U\log U))$, giving the proposition.
