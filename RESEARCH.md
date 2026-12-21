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
