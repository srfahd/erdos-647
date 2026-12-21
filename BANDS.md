# Many large violations in moving bands for Erdős problem 647

Erdős and Selfridge ask whether some $n>24$ satisfies $\tau(n-j)\le j+2$ at **every** $1\le j<n$. We bound the number of exceptions to a much larger supply of failures. The estimate holds on arbitrary intervals and, in Section 5, on sparse arithmetic progressions.

## Statement

Write $\tau(m)$ for the number of positive divisors of $m$. Logarithms are natural unless a base is indicated. Let $I$ be an arbitrary interval of $X$ consecutive positive integers. Put

$$
 T=\log X,\quad T^{1/3}\le D\le T,\quad L=\log D,\quad 3/2\le a\le 9/2,
$$

$$
 s_0=\lceil aL\rceil,\quad H=\left\lceil\frac{\sqrt L}{1+|a-2|\sqrt L}\right\rceil,\quad
 M=\frac{D^{f(a)}}{1+|a-2|\sqrt L},\qquad f(a)=a-1+a\log(2/a).
$$

For each $n$ count the shifts

$$
 U(n)=\#\{j\in\mathbb N:2^{s_0}\le j<2^{s_0+H},\ j<n,\ \tau(n-j)>2j\}.
$$

**Theorem.** There are absolute $c,C>0$ such that, uniformly for the indicated parameters and all sufficiently large $X$,

$$
 \#\{n\in I: U(n)<c M\}\le C X\exp\big(-c\min(M,T/D)\big).
$$

The exceptional-set estimate is useful when both $M$ and $T/D$ grow. It can be trivial when $D$ is comparable to $T$ or when $f(a)\le 0$. Each counted shift violates the inequality of Erdős and Selfridge for large $X$. The exception bound grows without bound, leaving open whether any single $n>24$ passes all the original tests.

### Consequences

* Fix $B\in\mathbb R$. With $D=\sqrt T$ and $a=2+B\sqrt{2}/((\log 2)\sqrt L)$, one has $M\asymp_B\sqrt T$ by Taylor expansion of $f$ at 2. Except at $O_B(X\exp(-c_B\sqrt T))$ centres, at least $c_B\sqrt T$ distinct shifts satisfy

$$
 \tau(n-j)-j\ge T^{\log 2}\exp(B\sqrt{\log T}).
$$

* More generally, take $|u|\le(\log T)^{1/6}$ and put $D=\sqrt T\exp(u^2/4)\sqrt{1+|u|}$, $a=2+u\sqrt{2/L}$. Then $f(a)L=L-u^2/2+O(|u|^3/\sqrt L)=L-u^2/2+O(1)$. Thus $M\asymp T/D\asymp G$ where $G=\sqrt T\exp(-u^2/4)/\sqrt{1+|u|}$. In the stated band starting at $2^{\lceil 2L+u\sqrt{2L}\rceil}$, at least $cG$ shifts work outside $O(X\exp(-cG))$ exceptions, with absolute constants uniform in $u$.
* For fixed $a\ne2$ with $f(a)>0$ and $D=o(T)$, the result applies even in a bounded number of dyadic blocks. For instance $a=3$, $D=\sqrt T$ gives a single block, with $M\asymp T^{(2+3\log(2/3))/2}/\sqrt{\log T}$.
* For $a=2$ and $\sqrt T\le D\le T$ there are $\gg D$ such shifts outside $O(X\exp(-cT/D))$ exceptions. The statement gives a vanishing exceptional proportion whenever $D=o(T)$ in this range.

The moderate-deviation conclusion holds **simultaneously** for all the indicated $u$ outside $O(X\exp(-c'\min_u G))$ exceptions. The continuum gives only $O((\log T)^{3/2})$ integer pairs $(s_0,H)$. For each realized pair, apply the estimate at one $u$ within a factor two of the supremum of $G$ for that pair. The counted shifts depend only on the pair. The union loss is absorbed by reducing the exponent constant since $\min_u G=T^{1/2-o(1)}$.

## Background and method

[Kenny Choi, *Erdős #647: small values and the typical scale*, v1.0.2, pp. 2–30](https://github.com/debussie/erdos647-small-values/blob/5c8228c5c3cd50afc32bab908c847e833f34bb85/Proof.pdf) proposes a square-root exponential exceptional-set estimate and further bounds for fixed growth exponents. We use his dyadic shifts, weighted small-divisor gain, prime blocks, interpolation and comparison with Poisson variables. [The gitfalconhub prefix audit](https://github.com/gitfalconhub/open-math-results/blob/922d29917d5054f2d73edb65c0cb30344315c9a7/Erdos-647/second-investigation/Choi-prefix-audit.md) already combines a shift of the bands with independent thinning to give $\gg\sqrt T$ violations below $T^{\log 2}$ with $O(X\exp(-c\sqrt T))$ exceptions on arbitrary intervals. [Juan Sebastián Ruiz Hortal, *Erdős Problem 647 on the Divisor Function: A Survey and Partial Results*, §§10, 12, 15 and Appendix 2](https://www.alphaxiv.org/abs/2612.erdos-divisor-function-partial-results) discusses exceptional-set estimates and studies the typical total number of violations.

[Foundation-0, AP.md](https://github.com/Foundation-0/math0/blob/ca16aab2febb907aac79e873262db78d5e55801a/studies/erdos-open-progress/erdos-647/sieve/AP.md) already gives multiplicity on progressions, the fixed positive central shift and fixed exponents between $\log 2$ and the critical exponent. That work also uses exact coefficient extraction, two Cauchy estimates and random selection. [Tobygodat, equations (5)–(6)](https://github.com/tobygodat/theorem-proofs/blob/6d32860e9700edfd15b013ccbcff0e911b45ae1f/erdos-647/research/second/stopped-transfer.md#L77-L121) considers growing multiplicities within a common prefix. We make no priority claim for these techniques or special cases.

Our result concerns the lower tail of the number of violations in a specific moving band. It allows a varying scale $D$, uniform deviations on either side of $a=2$, and a threshold $2j$ within the band. We extract a single coefficient of the interpolation polynomial, estimate both moments by complex integration, and use an orthogonal polynomial with variable thinning probability. We give the proof in full.

## 1. A local certificate

Set $V=2^{s_0+H}$, $R=\lfloor D^{1/4}\rfloor$, $Q=\operatorname{lcm}(1,\ldots,R)$. Let $K$ be the union of the $H$ blocks $2^s\le j<2^{s+1}$ with $s_0\le s<s_0+H$. Fix a residue $b$ modulo $Q$. For $j\in K$, let

$$
 t_j=\sum_{\substack{d\le R,\ d\mid b-j\\d\ {\rm squarefree}}}(a-1)^{\omega(d)},\quad
 u_j=\min\big(\lfloor\log_a t_j\rfloor,\lceil40\log_a L\rceil\big),\quad
 m_j=s+2-u_j ,
$$

where $\omega$ counts distinct prime factors. Divisors are positive, including when $b-j=0$.

For a block of length $N=2^s\ge D^{(3/2)\log 2}$, elementary counts give

$$
 \sum_j t_j\gg N L^{a-1},\qquad
 \sum_j t_j^2\ll N L^{a^2-1}.
$$

For the first bound, the sum of weights divided by $d$ up to $R$ is $\gg L^{a-1}$. Indeed take the product $\prod_{p\le R^{1/20}}(1+(a-1)/p)\asymp L^{a-1}$ by Mertens' estimate. Under its normalized weights the mean of $\log d$ is at most $4\sum_{p\le R^{1/20}}(\log p)/p\le(\log R)/2$ for large $R$, by Mertens' first theorem. Thus at least half the mass has $d\le R$. Each such $d$ divides at least $N/d-1\ge N/(2d)$ terms. For the second bound, divisibility by both $d,e$ holds at most $N/\operatorname{lcm}(d,e)+1\le 2N/\operatorname{lcm}(d,e)$ times, since $R^2\le N$. Summing gives at most $2N\prod_{p\le R}(1+(2(a-1)+(a-1)^2)/p)\ll N L^{a^2-1}$. All constants are uniform on the compact range of $a$. Since $a^{u_j}\ge (t_j-t_j^2/L^{40})/a$, we obtain

$$
 \sum_{j\text{ in block}}a^{u_j}\gg 2^s L^{a-1}. \tag{1}
$$

Put $y=\exp D$ and let $\mathcal P$ be the primes $V^2<p\le y$. Write $W_j(n)$ for the number of these primes dividing $n-j$. For $n>V$ in class $b$, one has $t_j\le a^{\omega_{\le R}(n-j)}$ by expanding over all subsets of the prime divisors up to $R$. These are disjoint from $\mathcal P$, so

$$
 W_j(n)\ge m_j\quad\Longrightarrow\quad
 \tau(n-j)\ge 2^{u_j+W_j(n)}\ge 2^{s+2}>2j. \tag{2}
$$

## 2. A prime model and a polynomial for each shift

For a uniform residue at $p\in\mathcal P$ at most one of the $V$ shifts $1,\ldots,V$ is hit. For any one of the possible outcomes, either zero or a specified unit vector, its probability divided by that under $V$ independent Poisson variables of mean $1/(p-V)$ equals

$$
 (1-V/p)\exp(V/(p-V)).
$$

The product of these ratios over $p$ is bounded by an absolute constant, since its logarithm is at most $2V^2\sum_{p>V^2}p^{-2}=O(1)$. Thus expectations of nonnegative functions in the independent uniform residue model are bounded by a constant times those under the independent Poisson model. The same holds after adding independent random variables with the same laws to both models.

By Mertens' estimate for the sum of prime reciprocals,

$$
 \lambda=\sum_{p\in\mathcal P}\frac{1}{p-V}
 =L-\log L+O(1).
$$

Indeed replacing $1/(p-V)$ by $1/p$ costs $O(1/V)$, and $\log\log(V^2)=\log L+O(1)$. Split the primes in decreasing order into consecutive blocks $\mathcal P_i$ indexed from $0$, of masses $\lambda_i=\sum_{p\in\mathcal P_i}1/(p-V)\in[1/2,1]$. This is possible by cutting at the first crossings of equal mass targets of size $\lambda/\lceil 3\lambda/2\rceil$, since the largest atom tends to zero. There are $O(L)$ blocks. For $y_i=\max\mathcal P_i$, Mertens' estimate and the mass of earlier blocks give $\log y_i\ll e^{-i/2}D$.

Set $d_i=d_0+i$, with the constant integer $d_0$ chosen below. For nonnegative integers $w$ define

$$
 P_i(z,w)=\sum_{k=0}^{d_i}\binom wk(z-1)^k,\qquad
 A_m(\mathbf w)=[z^m]\prod_i P_i(z,w_i).
$$

In the integer model $w_i$ counts the primes from block $i$ dividing the given shifted integer. Since $\deg P_i\le w_i$, one has $A_m(\mathbf w)=0$ whenever $\sum_i w_i<m$.

For independent $Z_i\sim\operatorname{Pois}(\lambda_i)$ and $m=m_j$, let $\alpha_j=\mathbb E A_m(\mathbf Z)$ and $\beta_j=\mathbb E A_m(\mathbf Z)^2$. Uniformly over $b,j,a$,

$$
 0<\alpha_j<1,\qquad \beta_j\le 2\alpha_j,\qquad
 \alpha_j\asymp e^{(a-1)\lambda}a^{-m}/\sqrt L. \tag{3}
$$

Here is a coefficient proof. For $|z|=a$, the expectation of the full binomial $z^{Z_i}$ is $\exp(\lambda_i(z-1))$. For $|z|=|w|=\sqrt a$, the expectation of $z^{Z_i}w^{Z_i}$ is $\exp(\lambda_i(zw-1))$. Both exponentials have magnitude at least $e^{-6}$. Replacing each full binomial by $P_i$ changes the corresponding expectation by at most

$$
 2\sum_{r>d_i}\frac{49^r}{r!},
$$

because the replacement is exact for $Z_i\le d_i$, and $|P_i(z,r)|\le (1+|z-1|)^r\le7^r$. The sum of these errors over all $i$ tends to zero as $d_0$ increases. By independence the product expectations thus equal $\exp(\lambda(z-1))$ and $\exp(\lambda(zw-1))$, respectively, with uniform relative errors of magnitude at most any prescribed $\epsilon>0$. This follows by bounding the product error by the exponential of the sum of the absolute relative errors minus one.

Taking $[z^m]$ in the first case and $[z^m w^m]$ in the second gives in both cases a main term $\pi_m=e^{-\lambda}\lambda^m/m!$. By the Cauchy coefficient formula the two errors are bounded by

$$
 \epsilon a^{-m} e^{-\lambda}
 \int_{-\pi}^{\pi}\exp(a\lambda\cos t)\frac{dt}{2\pi}
 \ll \epsilon a^{-m}e^{(a-1)\lambda}/\sqrt L .
$$

The double integral reduces to the same integral by periodicity, and the bound follows from $1-\cos t\gg t^2$ on this interval. Since $m=a\lambda+O(\sqrt L)$, Stirling's formula gives

$$
 \pi_m=e^{(a-1)\lambda}a^{-m}\Pr(\operatorname{Pois}(a\lambda)=m)
 \asymp e^{(a-1)\lambda}a^{-m}/\sqrt L=o(1).
$$

The last estimate is uniform as $a\log a-a+1$ is bounded below by a positive constant. Taking $\epsilon$ sufficiently small proves (3).

By (1) and (3), each dyadic block contributes

$$
 \gg \frac{D^{a-1} L^{1-a}}{\sqrt L}a^{-s}2^s L^{a-1}
 \asymp D^{f(a)}/\sqrt L
$$

to the sum of the $\alpha_j$. Indeed $|(s-aL)\log(2/a)|\ll1$ by the choice of $H$. Thus there is an absolute $a_0>0$ with

$$
 S=\sum_{j\in K}\alpha_j\ge a_0 M. \tag{4}
$$

## 3. Thinning and orthogonality

Choose a small absolute constant $\eta>0$ and set $G=\eta\min(M,T/D)$. Within the fixed class $b$, retain each shift independently with probability $q=G/S$, using independent indicators $B_j$. By (4) we may assume $q\le1/2$ by taking $\eta\le a_0/2$. Let $A_j$ now denote $A_{m_j}$ evaluated on the counts at shift $j$ and put

$$
 \mu_j=q\alpha_j,\quad Y_j=(\mu_j-B_j A_j)/2,\quad
 F=\sum_{\substack{E\subseteq K\\ |E|\le r}}\prod_{j\in E}Y_j,
 \qquad r=\lceil G\rceil.
$$

Under the independent Poisson model with the independent marks, the $Y_j$ are independent and centred, with $\mathbb E Y_j^2\le q\beta_j/4\le\mu_j/2$. Distinct subsets give orthogonal terms. Consequently

$$
 \mathbb E F^2\le F_0:=\sum_{\substack{E\subseteq K\\ |E|\le r}}\prod_{j\in E}(\mu_j/2).
$$

Normalize the unrestricted sum by $\prod_j(1+\mu_j/2)$. The resulting subset size is a sum of independent Bernoulli variables of total mean at most $G/2$. Markov's inequality and $\sum_j\mu_j=G$ imply

$$
 F_0\ge \tfrac12\prod_j(1+\mu_j/2)\ge \tfrac12\exp(G/4). \tag{5}
$$

For an actual integer $n>V$ in class $b$, if none of its $U(n)$ violations are retained then $F=F_0$ by (2) and the vanishing property. If $U(n)<a_0 M/32$, this event has probability at least

$$
 (1-q)^{U(n)}\ge\exp(-2q U(n))\ge\exp(-G/16).
$$

It follows that for each such $n$, $\mathbb E_B (F/F_0)^2\ge\exp(-G/16)$.

## 4. Transfer to integers

For each fixed set of marks expand $F$ as a polynomial in the indicators $1_{p\mid n-j}$. The sum of absolute coefficients of $A_j$ is at most

$$
 \prod_i\sum_{k\le d_i}\binom{|\mathcal P_i|}{k}2^k
 \le\prod_i(d_i+1)(2y_i)^{d_i}\le\exp(C_1 D).
$$

This follows by expanding the binomial in the hit count as the sum over subsets of distinct primes and bounding the coefficient norm of $(z-1)^k$ by $2^k$. The last bound uses $\sum_i(d_0+i)e^{-i/2}=O(1)$ and $O(L)$ blocks. As $|K|\le V$, $\log V=O(L)$, $F_0\ge1$ and $r\ge1$, the coefficient norm of $(F/F_0)^2$ is at most $\exp(C_2 r D)$ for a constant independent of $\eta,X,D,b,a$.

After imposing class $b$ modulo $Q$, each monomial is impossible or selects a single residue class modulo $Q$ times the product of the distinct primes appearing. Indeed primes in $\mathcal P$ are coprime to $Q$, and incompatible simultaneous shifts for the same prime have zero probability in both models. Each compatible class count on $I$ differs by at most one from $X/Q$ times the independent uniform residue probability. Averaging over marks and summing over $b$, the domination of Section 2, the orthogonality estimate and (5) give

$$
 \sum_{n\in I}\mathbb E_B(F/F_0)^2
 \ll X\exp(-G/4)+Q\exp(C_2 r D).
$$

In this sum the polynomial and marking probabilities at $n$ are those of its own class, and divisibility indicators at nonpositive arguments have the same usual meaning. If $G\ge1$, then $rD\le2\eta T$. Choose $\eta$ also so small that $2 C_2\eta\le1/4$. Since $\log Q\le R\log R=o(T)$, the last term is at most $X^{1/2}$ for large $X$. Section 3 now bounds the exceptional count by

$$
 V+O\big(X\exp(-3G/16)+X^{1/2}\exp(G/16)\big).
$$

Here $V=X^{o(1)}$ and $G\le\eta T^{2/3}$. If $G<1$ the claimed estimate follows from the trivial bound $X$ after increasing the constant. In both cases choose $c$ small enough to serve both as the fraction of $M$ and as the coefficient of $\min(M,T/D)$ in the exponent. This proves the theorem.

## 5. Arithmetic progressions

Fix $B>0$. The theorem also holds on each progression $n=n_0+ht$ of $X$ positive integers with $0\le t<X$ and integer $1\le h\le\exp(T^B)$. Constants may depend on $B$.

Take the prime set $T^{10+B}<p\le \exp D$ with $p\nmid h$. The cutoff exceeds $V^2$ since $V\le T^{(9/2)\log 2+o(1)}$. At most $T^B/\log 2$ distinct primes divide $h$, so their discarded reciprocal mass above this cutoff is $O(T^{-10})$. As $\log T/3\le L\le\log T$, we still have $\lambda=L-\log L+O_B(1)$ and the same block size estimates. The small divisors and the moment calculations are unchanged.

Write $Q'=Q/\gcd(Q,h)$. Each attainable $b$ modulo $Q$ corresponds to a single residue of $t$ modulo $Q'$, and there are $Q'$ such values of $b$. Each prime in the new set is coprime to $h$, so the model in Section 2 remains valid for $t$ uniform at each prime. The per-monomial discrepancy of Section 4 remains at most one with main factor $X/Q'$ and total error at most $Q'\exp(C_2rD)$. At most $V$ indices have $n\le V$. This proves the extension.

## 6. Many violations near the typical maximum

Write $W_0=\log T$ and let $A$ be the unique root of $f(A)=0$ in $(4,9/2)$. Put

$$
 \theta=\log(A/2),\quad v=A\log 2,\quad
 \kappa=\frac{\log 2}{2\theta},\quad q=\frac{\theta}{A\log 2},\qquad
 B_X=T^v W_0^{-\kappa}.
$$

For each $\exp(-\sqrt{W_0})\le z\le1$, at least $c z^{-q}$ different shifts $j\in[zB_X,4zB_X)$ have $\tau(n-j)>2j$ for all but $O(X\exp(-c z^{-q}))$ centres. This holds on the progressions of Section 5. In particular it bounds the lower tail of the maximum excess $F(n)=\max_{1\le j<n}(\tau(n-j)-j)$ at $zB_X$ for $n\ge2$.

Indeed set $x=\log(1/z)$, $D=Tz^q$ and $a=\log_2(zB_X)/L$. Here $L=W_0-qx$ and $a=A+O(W_0^{-1/2})$, so $H=1$ for large $X$. Since $A(1-\theta)=1$ and $f'(A)=-\theta$,

$$
 f(a)L=\theta(AL-aL)+O((\log W_0+x)^2/W_0)
 =\tfrac12\log W_0+qx+O(1).
$$

It follows that $M\asymp z^{-q}=T/D$. The selected block lies inside the asserted interval, proving the claim. The exponent is useful as $z$ tends to zero. Ruiz Hortal, second appendix, pp. 95–97, gives the single-maximum bound on an initial interval for $z\ge W_0^{-C}$ with fixed $C$. Here the shifts lie in one dyadic block and the parameter range reaches below every such power.

## 7. A single bound across all lower thresholds

Let $p=1/(2(v-\log 2))$. Uniformly for each $0<z\le 1$, in the same progressions,

$$
 \#\{n\in I:n\ge 2,\ F(n)\le zB_X\}
 \ll X\exp\big(-c\min(\sqrt T,z^{-p})\big).
$$

Here $I$ denotes the progression. To see this put $x=\log(1/z)$ and $x_0=(v-\log 2)W_0$. For $x\ge x_0$ take $D=\sqrt T$ and $a=2$, giving shifts at least $T^{\log 2}\ge z B_X$. For $0\le x\le x_0$, take

$$
 L=W_0-px,\qquad D=e^L,\qquad a=(vW_0-\kappa\log W_0-x)/(L\log 2).
$$

These parameters have $a$ between $2-O(\log W_0/W_0)$ and $A$. It suffices to show
$f(a)L-px\ge\log(1+|a-2|\sqrt L)-O(1)$, since $T/D=e^{px}$. The left side is concave in $x$ by concavity of $f$ and linearity of $L,aL$. At $0$ it is $\tfrac12\log W_0+O(1)$ and at $x_0$ it is $O((\log W_0)^2/W_0)$ in absolute value, by Taylor expansion at $A$ and $2$ respectively. At $x_0/2$ it is $\gg W_0$ by strict concavity of $f$ between $2$ and $A$, since dropping the term $-\kappa\log W_0$ changes the value by $O(\log W_0)$. Interpolating on the first half gives at least $\tfrac12\log W_0-O(1)$, sufficient there. On the second half it gives at least $c_1(x_0-x)-O(1)$. Here $|a-2|\sqrt L\ll (x_0-x+\log W_0)/\sqrt{W_0}$, so this lower bound suffices as well. The selected shifts are at least $zB_X$ in both cases.

This bound interpolates between two scales. Its exponent at the original constant threshold still has order $\sqrt{\log X}$, as in Choi's estimate. It does not imply that the exceptional set is empty.
