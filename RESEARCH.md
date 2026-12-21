# Erdős 647 · 21 December 2026

**Open.** Does any integer n > 24 satisfy τ(n−k) ≤ k+2 for every integer 1 ≤ k < n?
Here τ counts positive divisors. See the [catalogue](https://erdosproblemaday.com/problem/647)
and the [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/647.lean).

## Starting point

- [Cairn C-150](https://cairn-commons.com/claims/C-150) and [Sota, R110](https://github.com/Sota000-1/erdos-problem-647) report contiguous computational exclusions through 10²³.
- [Martini](https://github.com/rolottr/erdos-647-divisor-exclusion) reports a further exclusion on (10²³, 1.04 × 10²³]. The [site review](https://erdosproblemaday.com/submission/euzxdc) distinguishes Lean results from the full C++ computation.
- Our target is (1.04 × 10²³, 2 × 10²³]. We will state any coverage for that interval independently of earlier results. An exhaustive exclusion is partial. A survivor would need a separate proof for every shift.
- Sota's original program stops at 10²³. Its CUDA timings include per-interval setup and host checks. Extrapolation from a 3060 is not a measurement on other devices.

## Next step

Derive the wheel independently, measure stronger filters, and replay a known nonempty control before starting new intervals. Seek an argument for unbounded n in parallel.

## Domain and control

R110 packs about 7.7 trillion 64-bit words across 960 intervals. The experiment in
`wheels.py` compares the effect of prime powers and additional primes on the work.
The largest wheel tested reduces word count but requires many more lifts. We chose
a 2⁴·3·5·17·19·23 wheel on the multiplier and folded 29, 31, 37, 41 into the starts.
This gives 2,544,970,441,360 words. A second traversal swaps 41 for 43, producing
different words but the same intended post-sieve population. The original source
was inspected for method and timings. Our scanner is a fresh implementation.

`domain.py` and `confirm.cpp` generated identical rows by solving linear congruences
and enumerating gcd values, respectively. A serial host run agreed with the 4090
on the first two new rows. Both recovered the old fallback
12775179483099273960720 in a one-row control. Its k=14 test succeeds with
g=266 and a nonsquare composite cofactor. This checks only one row of earlier work.

The scanner and generator were pinned at db3f71d. Next step is to compare both
complete logs with the independent counts and reconcile every exceptional case.
The analytic approach studies the number of large violations in moving bands.
