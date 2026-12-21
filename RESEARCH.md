# Erdős 647 · 21 December 2026

**Open.** Does any integer n > 24 satisfy τ(n−k) ≤ k+2 for every integer 1 ≤ k < n?
Here τ counts positive divisors. See the [catalogue](https://erdosproblemaday.com/problem/647)
and the [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/647.lean).

## Starting point

- [Cairn C-150](https://cairn-commons.com/claims/C-150) and [Sota, R110](https://github.com/Sota000-1/erdos-problem-647) report contiguous computational exclusions through 10²³.
- [Martini](https://github.com/rolottr/erdos-647-divisor-exclusion) reports a further exclusion on (10²³, 1.04 × 10²³]. The [site review](https://erdosproblemaday.com/submission/euzxdc) distinguishes Lean results from the full C++ computation.
- Our target is (1.04 × 10²³, 2 × 10²³]. We will state any coverage for that interval independently of earlier results. An exhaustive exclusion is partial. A survivor would need a separate proof for every shift.
- Sota's original program stops at 10²³. Its CUDA timings include per-interval setup and host checks. Extrapolation from a 3060 is not a measurement on other devices.

## Initial plan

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

The scanner and generator were pinned at db3f71d. The verification goal was to compare both
complete logs with the independent counts and reconcile every exceptional case.
The analytic approach studies the number of large violations in moving bands.

## Analysis, limits and review

The analytic [band estimate](BANDS.md) and its applications to [quadratics](QUADRATIC.md) and [ranks](RANK.md) developed alongside the computation. A priority check found that [Foundation-0](https://github.com/Foundation-0/math0/tree/ca16aab2febb907aac79e873262db78d5e55801a/studies/erdos-open-progress/erdos-647/sieve) already used the coefficient and progression methods and proved a stronger lower bound for a related truncated test. We retain [the alternative argument](PERIODIC.md) with that caveat. The other main inputs are [Choi](https://github.com/debussie/erdos647-small-values), [Ruiz Hortal](https://www.alphaxiv.org/abs/2612.erdos-divisor-function-partial-results) and the [prefix audit](https://github.com/gitfalconhub/open-math-results/blob/922d29917d5054f2d73edb65c0cb30344315c9a7/Erdos-647/second-investigation/Choi-prefix-audit.md).

Three routes stop short of resolving the original question.

* Any fixed finite list of divisor-pair tests misses arbitrarily large common multiples of its divisors. If d divides both n and n−j it divides j, and 2τ(d) ≤ 2τ(j) ≤ j+2.
* Translating a hypothetical good centre gives nearby centres lacking large violations only over shifts comparable with the band. That is polynomial in log X, much smaller than the allowed exceptional count X exp(−c√log X).
* An exhaustive scan can prove existence by producing a witness. Every tested candidate here failed. An upper bound from verify.py --bound shows that an example up to 2 × 10²³ would need checks only up to shift 983037. Sorting exponents decreasingly onto consecutive primes preserves τ and minimizes the integer, so 144036 exponent vectors suffice to find the maximum 983040. This bound was not used to discard any candidate.

Independent AI reviews checked the analytic transfer, character sums, moment estimates, coverage argument, integer widths, full class reconstruction and exceptional cases. We added explicit ranges for the rank estimate and periodic lemma, clarified when a bound becomes trivial and separated prior methods from current claims. The audits now require exact correspondence of all CHECK records with certificates. No prior exclusion was assumed in the finite claim.


## Current status

Both traversals are complete. The [finite claim](PROOF.md) is supported by matching per-class statistics on 24,789 rows, 1,465,551,219 post-sieve candidates and 22 final rejections with two certificate sets. The CPU sample matched five production rows and the historical control. Five deliberate corruptions were rejected. The result uses 80 fixed shifts with maximum 1080. The calculation was conducted on a single RTX 4090. The code used for both full runs was identical. Reviewers should treat these as two traversals of a common implementation. No human peer review is claimed.

**Blocker for the full question.** A positive answer needs one witness. A negative answer needs an argument covering unbounded centres. Our finite tests miss some infinite families beyond the search range, and the upper bound for the exceptional count tends to infinity. Neither result closes that gap.

**Next mathematical step.** For the 80 fixed shifts, determine the strongest unconditional upper bound on the number of simultaneous survivors using their forced prime cofactors. To extend the present method to an impossibility proof one would also need a way to control the survivors as the shift set grows. The present work is ready to submit as partial.

## Submission — TA3EYP

On 21 December 2026, Erdős Problem a Day confirmed receipt of a **partial result** for #647 under Fahd Afwallah. The site displayed “RECEIVED · TA3EYP” and placed it in the review queue. Publication was authorized. The [prospective public page](https://erdosproblemaday.com/submission/ta3eyp) is conditional on publication. Receipt is not a verdict.

The submission points to [immutable revision 288b28e](https://github.com/srfahd/erdos-647/tree/288b28e9385bf69381248f3708c2d39fe8a0df10), including PROOF.md, BANDS.md, QUADRATIC.md and RANK.md. It identifies the finite exclusion and quadratic theorem as the primary checks, discloses the use of OpenAI Codex (GPT-6) and subagents, and specifies that the two traversals shared hardware and source. A fresh public clone of this exact revision passed bash check.sh before submission. The next review step is to compare any outside reproduction with the published per-row data and investigate the first discrepancy, if any.
