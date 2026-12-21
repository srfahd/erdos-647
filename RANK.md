# The size of the r-th largest excess over all predecessors

Let $X$ be a large integer, $T=\log X$, $W=\log T$ and $0<\delta<1$ fixed. Denote by $F_r(n)$ the $r$-th largest value, counted with multiplicity, among

$$
\tau(n-j)-j,\qquad 1\le j<n.
$$

Put $F_r(n)=0$ if fewer than $r$ values exist. Thus $F_1$ is the usual obstruction function. We treat all integer ranks $1\le r\le T^{1-\delta}$. Write $f(t)=t-1+t\log(2/t)$ as in [the moving-band estimate](BANDS.md). Define $b=b(r,X)>2$ by $f(b)=(\log r)/W$ and put

$$
 h=\log_2 b-1,\qquad q=h/b,\qquad
 B_r=T^{b\log 2} W^{-1/(2h)}.
$$

Since $f(2)=1$, $f'(t)=\log(2/t)<0$ for $t>2$ and $f(9/2)<0$, this determines $b$ uniquely. It lies in the compact interval $[b_\delta,b_*]\subset(2,9/2)$ where $f(b_\delta)=1-\delta$ and $f(b_*)=0$. In particular $h$ and $q$ have positive lower bounds depending only on $\delta$.

**Theorem.** Uniformly for these ranks, if $n$ is sampled uniformly from any interval of $X$ consecutive positive integers, then

$$
 \Pr(F_r(n)\le z B_r)\ll_\delta
    \exp(-c_\delta z^{-q}),\qquad
    e^{-\sqrt W}\le z\le 1. \tag{R1}
$$

For $n$ sampled uniformly from $(X,2X]$ one also has

$$
 \Pr(F_r(n)>z B_r)\ll_\delta z^{-h},\qquad z\ge 1. \tag{R2}
$$

Consequently the scale $B_r$ is tight on both sides on $(X,2X]$ for every such sequence of ranks. For $Z_r=\max(1,F_r(n))$ on $(X,2X]$ and each fixed real $p<\log_2 b_\delta-1$,

$$
 \mathbb E Z_r^p\asymp_{p,\delta} B_r^p. \tag{R3}
$$

These bounds apply uniformly to each rank separately. They do not assert that every rank satisfies the bounds simultaneously at the same centre.

The case $r=1$ has the critical scale of [Kenny Choi, pp. 14–25](https://github.com/debussie/erdos647-small-values/blob/5c8228c5c3cd50afc32bab908c847e833f34bb85/Proof.pdf). [Juan Sebastián Ruiz Hortal, Appendix II](https://www.alphaxiv.org/abs/2612.erdos-divisor-function-partial-results) gives the reciprocal moments and a lower-tail estimate down to every fixed negative power of $W$ for that rank. His §15.5 treats ranked excesses within shorter windows of length $T^{2\log 2-1+o(1)}$. His §15.13, pp. 57–58, also ranks all predecessors for **fixed** $r$, proving a lower-tail bound for $W^{-A}\le z\le1$ with rank-dependent constants and deriving a multiple-coverage theorem. Here we retain all predecessors, allow growing ranks, and track the dependence on rank. The upper bound below uses the squarefull decomposition of Choi's §1 and a uniform tilt of the Hardy–Ramanujan bound.

## Lower tail

Set $Y=zB_r$, $v=z^{-q}$, $D=T/v$, $L=\log D$ and $a=(\log_2 Y)/L$. Then $L=W+O(\sqrt W)$, and
$$
 (a-b)L=b\log v-\frac{\log(1/z)}{\log 2}
              -\frac{\log W}{2h\log 2}=O_\delta(\sqrt W).
$$
Hence $T^{1/3}\le D\le T$ and $a\in[3/2,9/2]$, with $a$ uniformly separated from 2 for sufficiently large $X$. Since $f'(b)=-h\log 2$ and $f(b)-b f'(b)=b-1$, Taylor's formula yields
$$
\begin{aligned}
 f(a)L
 &= \log r-(b-1)\log v+h\log(1/z)+\tfrac12\log W+O_\delta(1)\\
 &= \log r+\log v+\tfrac12\log W+O_\delta(1).
\end{aligned}
$$
In the moving-band estimate, $M\asymp_\delta rv$, $T/D=v$, and $H=O_\delta(1)$. Outside a proportion $O_\delta(\exp(-c_\delta v))$, at least $c'_\delta rv$ different shifts $j\ge 2^{\lceil aL\rceil}\ge Y$ satisfy $\tau(n-j)>2j$. Each has excess strictly exceeding $Y$. For $v\ge 1/c'_\delta$ this gives $F_r(n)>Y$. For bounded $v$ increase the implied constant in (R1).

## Upper tail

For $1\le y\le 2X$ and integers $k\ge0$, let $N_k(y)$ count the positive integers up to $y$ with exactly $k$ distinct prime divisors. We claim
$$
 N_k(y)\ll y T^{b-1}b^{-k}/\sqrt W. \tag{R4}
$$
For $k\ge1$ and $y\ge e^e$, the [Hardy–Ramanujan inequality, Lemma B, (3.11)](https://ramanujan.sirinudi.org/Volumes/published/ram35.html) bounds $N_k(y)$ by a constant times
$$
 \frac y{\log y}\frac{(\log\log y+C)^{k-1}}{(k-1)!}
 =\frac y{\log y} b^{1-k}e^\lambda
    \Pr(\operatorname{Pois}(\lambda)=k-1),\qquad
 \lambda=b(\log\log y+C)
$$
for an absolute $C\ge0$. Every atom is $O(\lambda^{-1/2})$ by Stirling's formula. Now $s^{b-1}/\sqrt{\log s}$ is increasing for $s\ge e$ and $b>2$. Substituting $s=\log y\le\log(2X)$ proves (R4). The cases $k=0$ and $y<e^e$ are immediate since only bounded $k$ are then relevant.

Write $m=du$ uniquely with $d$ squarefull, $u$ squarefree and $(d,u)=1$, including $d=1$. Then $\tau(m)=\tau(d)2^{\omega(u)}$. Put $s=\log_2 b=1+h$. For every $t>0$, summing (R4) over the possible values $k\ge\max(0,\lceil \log_2(t/\tau(d))\rceil)$ gives
$$
 \#\{m\le 2X:\tau(m)\ge t\}
 \ll \frac{XT^{b-1}t^{-s}}{\sqrt W}
      \sum_{d\ \mathrm{squarefull}}\frac{\tau(d)^s}{d}
 \ll \frac{XT^{b-1}t^{-s}}{\sqrt W}.
$$
The series converges uniformly by the Euler factors $1+\sum_{e\ge2}(e+1)^s p^{-e}=1+O(p^{-2})$ for $1<s<3$.

If $F_r(n)>Y$, at least $r$ shifts have $\tau(n-j)>Y+j$. Sum the last estimate over $j\ge1$, with $m=n-j$, using $\sum_{j\ge1}(Y+j)^{-s}\le Y^{-h}/h$. This gives
$$
 \Pr(F_r(n)>Y)\ll_\delta \frac{T^{b-1}Y^{-h}}{r\sqrt W}.
$$
For $Y=zB_r$ use $b-1-bh\log 2=f(b)$ and $T^{f(b)}=r$ to obtain (R2).

## Moments

Write $V_r=Z_r/B_r$. By (R1)–(R2), a fixed compact subinterval of $(0,\infty)$ carries probability at least $1/2$ uniformly, giving the lower bound in (R3). For $0<p<\log_2 b_\delta-1$ integrate (R2) against $p z^{p-1}$ for $z\ge1$. For $p=-\gamma<0$, integration of (R1) against $\gamma z^{-\gamma-1}$ from $e^{-\sqrt W}$ to 1 is bounded uniformly because $q$ is bounded below. On $V_r\le e^{-\sqrt W}$ the contribution is at most
$$
 B_r^\gamma O_\delta\big(\exp(-c_\delta e^{q\sqrt W})\big)=o(1),
$$
since $\log B_r=O(W)$. This proves (R3).

## Application to multiple coverage

Extend the fixed-rank result of Ruiz Hortal §15.13. For every integer $m\ge1$ put
$$
 I_m=\{m+1,\ldots,m+\max(0,\tau(m)-3)\}.
$$
Let $N_r(X)$ be the minimum number of these intervals needed so that each integer $n\in (X,2X]$ belongs to at least $\min(r,U(n))$ selected intervals, with $U(n)$ the number of all intervals containing $n$. Then uniformly for $1\le r\le T^{1-\delta}$,
$$
 N_r(X)\asymp_\delta \frac{rX}{B_r}.
$$

For the lower bound (R1) gives $U(n)\ge r$ on at least half the centres, by taking a sufficiently small fixed $z$ with $zB_r>2$. At height $Y=A B_r$, the proof of (R2) bounds the total number of pairs $(m,n)$ with $X<n\le 2X$, $1\le m<n$ and excess $m+\tau(m)-n>Y$ by $O_\delta(rX A^{-h})$. A sufficiently large fixed $A$ makes this less than $rX/4$. Thus at least $rX/4$ incidences in any cover have excess in $(2,Y]$, and any one origin contributes at most $Y$ such incidences.

For the upper bound apply the covering argument of Ruiz Hortal. Start at $x_1=X+1$. At step $i$ take the $r$ origins giving largest excesses at $x_i$, omitting any excess below 3. Advance to $x_{i+1}=x_i+g(x_i)$ with $g(x)=\max(1,F_r(x)-2)$. Stop when the next point exceeds $2X$. Each step meets the demand up to but excluding the next point, since either it advances by one or all $r$ origins remain active throughout. Keep the union of the selected intervals.

To count steps, $F_r(y)+y$ is nondecreasing on the range considered, by inclusion of the lists of $m+\tau(m)$ as $y$ increases. Thus for $x_{i-1}<y\le x_i$, one has $g(y)\le g(x_i)+x_i-y$, giving
$$
 \sum_{x_{i-1}<y\le x_i}\frac1{g(y)}
 \ge\log\left(1+\frac{g(x_{i-1})}{g(x_i)}\right)
 \ge\log 2+\tfrac12\log\frac{g(x_{i-1})}{g(x_i)}.
$$
The first bound uses the integral of a decreasing function, the second the arithmetic-geometric mean inequality. The logarithms telescope to an endpoint error $O(\log X)$ since $1\le g\le 2\sqrt{2X}$. Since $1/g(y)\le3/Z_r(y)$, (R3) bounds the number of steps by $O_\delta(X/B_r+\log X)=O_\delta(X/B_r)$. At most $r$ intervals are selected per step. This counts the cost of covering points by exact intervals and does not decide whether every point is covered.
