"""Audit the recorded intervals and find 16 explicit divisors for each CHECK.
Usage: python3 -B elementary.py >build/factors.json
No third-party packages, no repository imports. Requires Python 3.10+.
"""

import json
import sys
from pathlib import Path
from math import gcd, prod, isqrt, lcm
from itertools import combinations
from collections import Counter

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
RESULTS = ROOT / "results"
M, W = 360360, 1782960
D = M * W
LO, HI = 104 * 10**21, 200 * 10**21
FIRST, LAST = LO // M + 1, HI // M
U64 = 2**64


def report(*args):
    print(*args, file=sys.stderr, flush=True)


def require(condition, *message):
    if not condition:
        raise ValueError(message)


def witnesses(n):
    # No primality test. Group whole powers as one base, including 49 or 343.
    for k in (7, 11, 13):
        rest = n - k
        factors = []
        for d in range(3, 135001, 2):
            if rest % d:
                continue
            power = 1
            while rest % d == 0:
                power *= d
                rest //= d
            factors.append(power)
            if len(factors) == 3 and rest > 1:
                return dict(n=str(n), k=k, factors=factors + [rest])
    raise ValueError(f"No witness for {n}")


def check_witness(w):
    n, k, f = int(w["n"]), w["k"], w["factors"]
    require(LO < n <= HI and 1 <= k <= 13 and len(f) == 4, n, "range")
    require(all(type(x) is int and x > 1 for x in f) and prod(f) == n - k, n, "product")
    require(all(gcd(a, b) == 1 for a, b in combinations(f, 2)), n, "gcd")
    # Enumerate directly, independently of the gcd argument.
    ds = {prod(g) for j in range(5) for g in combinations(f, j)}
    require(len(ds) == 16 > k + 2 and all((n - k) % d == 0 for d in ds), n, "divisors")


def verify_original(c, n):
    k = c["k"]
    require(str(n) == c["n"] and 1 <= k <= 1200, n, "json mismatch")
    m = n - k
    ds = {1}
    for base, exp in c["factors"]:
        ds = {x * base**i for x in ds for i in range(exp + 1)}
    q, rem = divmod(m, max(ds))
    require(
        rem == 0 and gcd(q, max(ds)) == 1 and all(m % d == 0 for d in ds), n, "original"
    )
    if c["rule"] == "fermat":
        require(q > 2 and isqrt(q) ** 2 != q and pow(2, q - 1, q) != 1, n, "fermat")
        t = 4
    else:
        require(c["rule"] == "product", n, "rule")
        t = 1 + (q > 1)
    require(len(ds) * t > k + 2, n, "original lower bound")


def classes():
    # Build all divisors from complements, then count their divisors directly.
    divisors = sorted(
        {y for x in range(1, isqrt(D) + 1) if D % x == 0 for y in (x, D // x)}
    )
    tau = {d: sum(d % b == 0 for b in divisors if b <= d) for d in divisors}
    m = 1
    for p in (2, 4, 3, 8, 5, 9, 7, 11, 13):
        for r in range(gcd(m, p), p, gcd(m, p)):
            require(
                any(
                    m % k == 0
                    and k % p == r
                    and lcm(k, p) ** 2 < LO - k
                    and 2 * tau[lcm(k, p)] > k + 2
                    for k in range(1, 25)
                ),
                m,
                p,
                r,
            )
        m = lcm(m, p)
    require(m == M, "gate")
    alive = bytearray(b"\x01") * W
    hits = []
    for d, t in tau.items():
        g = gcd(d, M)
        period = d // g
        step = pow(M // g, -1, period)
        for k in range(g, min(4 * t - 2, 1201), g):
            start = k // g * step % period
            if d * d < 10**22 - 1200 and 2 * t > k + 2:
                alive[start::period] = bytes(len(range(start, W, period)))
            elif d <= 90_000_000:
                hits.append((k, start, period))
    marked = {i: set() for i, ok in enumerate(alive) if ok}
    for k, start, period in hits:
        for i in range(start, W, period):
            if alive[i]:
                marked[i].add(k)
    require(len(marked) == 24789, "classes")
    require((90_000_000 * 1021) ** 2 < LO - 1200, "paired divisor bound")
    return marked


def expected_row(r, marks, primes):
    # Write t=start+jW for j>=0. One full period in j is the product P.
    # Pack the shortest partial interval (or its complement) as a Python int.
    # One bit per j, bit AND imposes the four sieve conditions exactly.
    start = FIRST + (r - FIRST) % W
    P = prod(primes)
    cycles, rem = divmod((LAST - start) // W + 1, P)
    if rem > P // 2:
        start += rem * W
        rem = P - rem
        cycles += 1
        sign = -1
    else:
        sign = 1
    bits = (1 << rem) - 1
    lifts = 1
    for p in primes:
        inv = pow(D, -1, p)
        excluded = {(k - M * start) * inv % p for k in marks}
        lifts *= p - len(excluded)
        allowed = (1 << p) - 1 - sum(1 << j for j in excluded)
        key = (p, rem)
        if key not in repeats:
            repeats[key] = ((1 << (p * ((rem + p - 1) // p))) - 1) // ((1 << p) - 1)
        bits &= allowed * repeats[key]
    positions = cycles * lifts + sign * bits.bit_count()
    require(1 < cycles % 64 < 63, r, "word alignment")
    return lifts, ((cycles + 63) // 64) * lifts, positions


repeats = {}
primes_all = [p for p in range(29, 1022) if all(p % d for d in range(2, isqrt(p) + 1))]


def check_log(last, marked):
    data = iter((RESULTS / f"r{last}.txt").read_text().splitlines())
    checks = []
    total = [0] * 4
    stats = []
    for r, ks in marked.items():
        line = next(data)
        pending = []
        while line.startswith("CHECK "):
            n = int(line.split()[1])
            require(
                line == f"CHECK {n}" and LO < n <= HI and n % D == M * r,
                n,
                "out of row",
            )
            require(
                all(n % p not in {k % p for k in ks} for p in primes_all), n, "sieve"
            )
            pending.append(n)
            line = next(data)
        require(pending == sorted(set(pending)), r, "misordered")
        checks += pending
        j, l, w, pos, count, s, sq = map(int, line.split())
        require(
            j == r and (l, w, pos) == expected_row(r, ks, (29, 31, 37, last)),
            r,
            "domain",
        )
        require(
            len(pending) <= count <= pos and 0 <= s < U64 and 0 <= sq < U64, r, "stats"
        )
        require(
            (s - r * count) % gcd(W, U64) == 0
            and (sq - 2 * r * s + r * r * count) % gcd(W * W, U64) == 0,
            r,
            "moments",
        )
        total = [a + b for a, b in zip(total, [l, w, pos, count])]
        stats.append((count, s, sq))
    require(len(checks) == len(set(checks)) == 22, "check list")
    trailer = "END " + " ".join(
        str(x) for x in [104, 200, last, len(stats), *total, len(checks)]
    )
    require(next(data) == trailer and next(data, None) is None, "trailer")
    report(trailer)
    return checks, stats


if __name__ == "__main__":
    marked = classes()
    report("Classes and gate verified", len(marked))
    checks, stats = check_log(41, marked)
    original = [
        json.loads(line) for line in (RESULTS / "proofs.jsonl").read_text().splitlines()
    ]
    require(len(original) == len(checks), "proof count")
    ws = []
    for n, c in zip(checks, original):
        verify_original(c, n)
        w = witnesses(n)
        check_witness(w)
        ws.append(w)
    report("Verified originals:", Counter(c["rule"] for c in original))
    report("Four coprime factors:", Counter(w["k"] for w in ws))
    print(
        "[\n" + ",\n".join(json.dumps(w, separators=(",", ":")) for w in ws) + "\n]",
        flush=True,
    )
    if (RESULTS / "r43.txt").is_file():
        require((checks, stats) == check_log(43, marked), "second run")
        report("Matched r43")
