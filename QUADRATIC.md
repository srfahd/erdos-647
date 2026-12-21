# Many violations along sparse quadratic sequences

This supplement to [the moving-band estimate](BANDS.md) concerns centres in thin sets. The interval count alone could leave all the values of a fixed quadratic exceptional. Here the size parameter is the number of **arguments** in the progression.

**Theorem.** Fix $B>0$. Use $X,T,D,L,a,s_0,H,V,M,U$ as in the moving-band estimate. Let $P(z)=A z^2+E z+C$ have integer coefficients of absolute value at most $T^B$, with $A\ne0$. Let $h,b$ be integers with $1\le h\le\exp(T^B)$ and $b$ unrestricted. For $X$ consecutive integer arguments $t$, put $n_t=P(ht+b)$. Uniformly for these choices,
$$
 \#\{t:n_t>0,\ U(n_t)<c_B M\}\le C_B X\exp(-c_B\min(M,T/D)).
$$
The same result holds for linear $P$ with $E\ne0$. For example, take $P(z)=360360(z^2+1)$ and $D=\sqrt T$, $a=2$. In any interval of $X$ arguments this gives $\gg\sqrt{\log X}$ violations in the indicated band outside $O(X\exp(-c\sqrt{\log X}))$ exceptions. This family already satisfies the necessary divisibility condition $360360\mid n$.

[Foundation-0](https://github.com/Foundation-0/math0/blob/ca16aab2febb907aac79e873262db78d5e55801a/studies/erdos-open-progress/erdos-647/sieve/AP.md) treats progressions. [Tobygodat](https://github.com/tobygodat/theorem-proofs/blob/6d32860e9700edfd15b013ccbcff0e911b45ae1f/erdos-647/research/second/algebra/quadratics.md) studies fixed windows for scaled squares minus a constant. Here the number of shifts grows, and the exceptional set is measured over the arguments of a varying polynomial.

### Discriminants and prime blocks

Retain the notation $K,Q,R,y$ of the moving-band proof. Use the primes
$$
 \mathcal P=\{p:Z<p\le y,\ p\nmid h\},\qquad Z=T^{20B+50}.
$$
Here $Z<y$ for sufficiently large $X$, $V\le T^4$, and $Z>V^2$. The lost reciprocal mass from primes dividing $h$ above $Z$ is at most $(\log h)/(Z\log Z)=o(1)$. For $A\ne0$ define
$$
 \Delta_j=E^2-4A(C-j).
$$
Except for at most one $j$ with $\Delta_j=0$, write $\Delta_j=d_j z_j^2$ with $d_j$ a signed squarefree integer and $z_j>0$. Since $0<|\Delta_j|\le T^{2B+6}=:J<Z$, the number of roots of $P(ht+b)\equiv j\pmod p$ is
$$
 r_p(j)=1+\chi_{d_j}(p),\qquad \chi_d(p)=(d/p).
$$
Here $(d/p)$ is the Legendre symbol. For the zero discriminant the root count is one. In the linear case all counts are one.

We show that, after discarding a small set of shifts in the quadratic case, uniformly in $Z\le w\le y$,
$$
 \sum_{\substack{p\in\mathcal P\\p\le w}}\frac{r_p(j)}p
 =\log\log w-\log\log Z+O(1). \tag{A}
$$
This avoids any hypothesis about the distribution of primes in individual progressions. Here is an elementary large-sieve argument specialized to the long blocks used here.

For every signed squarefree $d$ with $1\le |d|\le J$, extend $\chi_d$ to odd integers by the Jacobi symbol and to even integers by zero. Partition $(Z,y]$ into dyadic pieces $(Y,\min(2Y,y)]$. On the integers in each piece the squared Euclidean norm of each character is at most $Y+1$. Two distinct rows have inner product $O(J^2)$, since their product is periodic modulo $8|d d'|$ and has mean zero. Indeed, on the units it is a nontrivial character by quadratic reciprocity. If the squarefree part of $dd'$ has an odd prime factor, take a unit equal to $1$ modulo $8$ which is a quadratic nonresidue at one such factor and a residue at all other odd factors, using the Chinese remainder theorem. The remaining possibilities for the squarefree part are $-1,2,-2$, whose characters are nontrivial modulo $8$. The product vanishes on the nonunits.

Thus the Gram matrix has absolute row sums $O(Y+J^3)=O(Y)$. Its operator norm has the same upper bound. Applying the character matrix to the vector equal to $1/p$ at primes $p\in\mathcal P$ and zero otherwise gives
$$
 \sum_d\left|\sum_{\substack{p\in\mathcal P\\Y<p\le\min(2Y,y)}}\frac{\chi_d(p)}p\right|^2
 \ll Y\sum_{Y<p\le2Y}\frac1{p^2}\ll\frac1{\log Y},
$$
using Chebyshev's bound for the prime count. By the triangle inequality in $\ell^2(d)$, the sum of the **absolute** character sums over complete pieces has norm
$O(\sum_{0\le i\le D/\log 2}(\log Z+i\log 2)^{-1/2})=O(\sqrt D)$.
Hence only $O(D)$ signed kernels have this sum exceeding one. A single incomplete piece contributes $O(1)$ trivially. Mertens' estimate now gives (A) except for these kernels.

To count shifts with exceptional kernels uniformly in the coefficients, write $\Delta_j=g(u+v j)$ with $g>0$ the greatest common divisor of $E^2-4AC$ and $4A$, so $\gcd(u,v)=1$. Multiplication by $g$ followed by removal of square factors permutes signed square classes. Thus we need to count shifts with $u+v j=d z^2$ for $O(D)$ signed squarefree integers $d$. For a fixed $d$ admitting a solution, $\gcd(d,v)=1$ and $z^2\equiv u/d\pmod{|v|}$. This congruence has at most $2^{\omega(|v|)+1}=D^{o_B(1)}$ root classes, by the prime-power counts for square roots of units (at most two at odd prime powers and four at powers of two). The last estimate follows from $|v|\le4T^B\le4D^{3B}$ and $\omega(m)!\le m$. As $j$ varies in $[1,V]$, positive $z$ lie in an interval of length at most $\sqrt{|v|V/|d|}$. Each kernel therefore contributes at most $2^{\omega(|v|)+1}(1+\sqrt{V/(|v|\,|d|)})$ shifts. Summing the resulting bounds over the exceptional kernels, using $\sum_{i\le O(D)}i^{-1/2}\ll\sqrt D$, gives at most
$$
 D^{o_B(1)}(D+\sqrt{VD})
$$
discarded shifts, including the possible zero discriminant. This is $o(2^{s_0}/L^{40})$, since $V=2^{s_0}D^{o(1)}$ and $2^{s_0}\ge D^{(3/2)\log 2}$ with $(3/2)\log 2>1$. The linear case needs no deletion.

### Applying the moving-band argument

Fix the parameter $t$ modulo $Q$, so $n_t$ has a fixed residue modulo $Q$. Section 1 applies with this residue. Each discarded shift costs at most $a L^{40}$ in (1), so the lower bound on every dyadic block persists. Use the remaining shifts for the detector.

For each $p$ set $R_p=\sum_{j=1}^V r_p(j)\le2V$. Distinct labels are disjoint modulo $p$ because $p>V$. The uniform law of the labels is dominated by independent Poisson variables of means $r_p(j)/(p-R_p)$ with likelihood ratio $(1-R_p/p)\exp(R_p/(p-R_p))$ on its support. The product of these ratios is $O(1)$ since $V^2\sum_{p>Z}p^{-2}=O(1)$. For each retained label replacing $p$ by $p-R_p$ in (A) costs $O(V/Z)$ in total. Thus the mean for that label is
$$
 \lambda_j=L-\log L+O_B(1),
$$
because $\log T$ lies between $L$ and $3L$. Construct the prime blocks separately for each label, ignoring zero atoms, by the same equal-mass rule as in Section 2. Formula (A) on prefixes gives $\log y_{i,j}\ll_B e^{-i/2}D$ for the largest prime of block $i$ at label $j$. The block masses lie in $[1/2,1]$ as before. In the independent Poisson comparison all distinct labels are still independent, even when their block decompositions differ. The coefficient argument of Section 2 uses only these mass bounds and $m_j=a\lambda_j+O_B(\sqrt L)$, so (3) and (4) hold with constants depending on $B$. Section 3 now applies verbatim, since the total count $U$ bounds the count among retained labels.

Finally, in Section 4 a compatible monomial involving $s$ distinct primes selects at most $2^s$ classes of $t$ modulo $Q$ times their product, intersected with the fixed residue of $t$ modulo $Q$. Its discrepancy is at most $2^s$ and its main term is given by the uniform residue model. Pay for this by counting every indicator with coefficient weight two, replacing $(2y_i)^{d_i}$ there by $(4y_{i,j})^{d_i}$. The bound $\exp(O_B(rD))$ on the weighted coefficient norm follows unchanged. The number of arguments with $0<n_t\le V$ is at most $2V$, by the degree bound. Restricting to positive values can only decrease the total sum of nonnegative squares in the transfer. This proves the claimed estimate.

### A family invisible to small-divisor filters

Take $Y=\lfloor T^5\rfloor$, $h=\operatorname{lcm}(1,\ldots,Y)$, and $n_t=360360(ht)^2$ for $X<t\le 2X$. Then $\log h\le Y\log Y\le T^6$ eventually. If $1\le d\le Y$ divides $n_t-j$, then $d\mid j$, so $2\tau(d)\le 2\tau(j)\le j+2$. Each proper divisor is at most $j/2$, so $\tau(j)\le 1+j/2$. In fact $\#\{d\le Y:d\mid n_t-j\}\le\tau(j)$ because every such $d$ divides $j$. Doubling the entire truncated count cannot exclude $n_t$ at any shift.

Yet with $a=2$ and $D=\sqrt T$, all but $O(X\exp(-c\sqrt T))$ of these arguments give at least $c\sqrt T$ shifts with $\tau(n_t-j)>2j$. Each of these shifts counted by $U$ has $j\le V\le Y$ so $j\mid h$ and $h\mid n_t/j$. The factor $n_t/j-1$ is coprime to every prime at most $Y$. It follows that $\tau(n_t/j-1)>2j/\tau(j)$. Thus the obstruction can be forced beyond a growing divisor cutoff even on this sparse sequence.
