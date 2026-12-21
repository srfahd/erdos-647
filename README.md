# Erdős 647 · 80 shifts and many violations on sparse sequences

**Fahd Afwallah · 21 December 2026 · Partial results for external review**

[Erdős and Selfridge](https://erdosproblemaday.com/problem/647) ask whether some integer n > 24 satisfies τ(n−j) ≤ j+2 for every integer 1 ≤ j < n. Here τ counts positive divisors. **The existence question remains open.**

## Two results to check first

1. **[Finite exclusion](PROOF.md).** For every integer in (1.04 × 10²³, 2 × 10²³], one of 80 explicit shifts violates the inequality. We use a GPU sieve and exact CPU tests. All [22 exceptional cases](results/factors.json) admit short certificates of 16 distinct divisors each. The interval follows [Martini's reported upper endpoint](https://github.com/rolottr/erdos-647-divisor-exclusion). We have not rerun the entire earlier range.
2. **[Quadratic sequences](QUADRATIC.md).** For instance, among X consecutive positive arguments t, all but O(X exp(−c√log X)) give n = 360360(t²+1) with at least c√log X distinct shifts satisfying τ(n−j) > 2j. The proof covers varying quadratic polynomials on progressions. The final example uses a growing modulus to evade the small-divisor filters. The argument uses the [moving-band theorem](BANDS.md), which gives a joint bound on the number, location and size of violations.

[Ranked excesses](RANK.md) applies the moving-band estimate to the r-th largest value of τ(n−j)−j over all predecessors, allowing r to grow. [Truncated tests](PERIODIC.md) is a supplementary argument for arbitrary translates, with stronger related prior bounds cited there. [Research log](RESEARCH.md) records failed routes, earlier work and limits.

## Reproduce

From the repository root use Python 3.10+ and a C++17 compiler supporting unsigned 128-bit integers. All Python code uses the standard library.

~~~sh
bash check.sh
~~~

This recomputes the full search domain in several ways, checks the logs, validates both collections of exceptional certificates and prints the 80 shifts. It cannot certify every GPU or host elimination from aggregate logs.

For a small serial replay with GMP development headers on a 64-bit LP64 host, run the following command.

~~~sh
bash sample.sh
~~~

For the **full search**, use Linux with an NVIDIA GPU, CUDA, GMP development headers and OpenMP. The recorded scanner used an RTX 4090, CUDA 12.8.93, GMP 6.3.0 and 12 host threads. Change ARCH for other devices.

~~~sh
ARCH=sm_89 OMP_NUM_THREADS=12 bash reproduce.sh
~~~

The script runs the audits and a known control, repeats the two exhaustive scans and compares their deterministic inventories byte for byte with the published ones. Progress timings are separate. The underlying [scanner](sieve.cu) and [class generator](domain.py) were pinned at [db3f71d](https://github.com/srfahd/erdos-647/commit/db3f71d06c5c16d7b503c2749fee68927f6d2d8f). The sample and both full partitions share code. A full replay by a different implementation would be valuable.

## Authorship and status

Fahd Afwallah directed the research. OpenAI Codex (GPT-6) and its subagents developed the arguments, implemented and ran the computations, and reviewed the drafts adversarially. These are AI-assisted research claims awaiting outside review. No human peer review or formal kernel check of this work is claimed.
