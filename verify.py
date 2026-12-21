#!/usr/bin/env python3
"""One-sided final checks for Erdős #647. Python 3.9+, standard library.

Default input is one decimal n per line. Output consists of fallback
certificates as JSON lines, with counts on stderr. --all emits certificates
for quick rejections too. --check validates each JSON certificate
individually, not the completeness of a search. --bound computes the largest
shift needed for a positive witness in the target range.
Exit 0 = success, 2 = invalid input, 4 = at least one undecided n.
"""

import argparse
import json
import sys
from functools import lru_cache
from math import gcd, isqrt

LO, HI = 10**21, 2 * 10**23
FAST = (2, 1, 3, 4, 5, 6, 8, 9, 10, 12, 18, 20, 24)
TRIAL = 10000
K_MAX = 1200  # rejection heuristic only


def require(ok, message):
    if not ok:
        raise ValueError(message)


def primes(limit):
    sieve = bytearray([1]) * (limit + 1)
    for p in range(2, limit + 1):
        if sieve[p]:
            yield p
            for i in range(p * p, limit + 1, p):
                sieve[i] = 0


@lru_cache(None)
def split(g):
    """Fully factor g, used only for the small fast-path divisors."""
    out, p = [], 2
    while p * p <= g:
        if g % p == 0:
            e = 0
            while g % p == 0:
                e += 1
                g //= p
            out.append((p, e))
        p += 1
    if g > 1:
        out.append((g, 1))
    return tuple(out)


@lru_cache(None)
def tau(g):
    t = 1
    for _, e in split(g):
        t *= e + 1
    return t


def four(q):
    # For q>2 a base-2 Fermat failure proves compositeness. A nonsquare
    # composite has two distinct proper factors greater than one.
    return q > 2 and isqrt(q) ** 2 != q and pow(2, q - 1, q) != 1


def quick(n):
    for k in FAST:
        m = n - k
        g = gcd(m, k**3)
        t = tau(g)
        if 2 * t > k + 2 and g * g < m:
            return k, g, "pairs"
        if 4 * t > k + 2:
            q = m // g
            if gcd(g, q) == 1 and four(q):
                return k, g, "fermat"
    return None


def certificate(n, k, factors, rule):
    return dict(n=str(n), k=k, factors=[[p, e] for p, e in factors], rule=rule)


@lru_cache(None)
def trial_primes():
    return tuple(primes(TRIAL))


def fallback(n):
    # Locate all small prime hits simultaneously. Process by shift.
    hit = [[] for _ in range(K_MAX + 1)]
    for p in trial_primes():
        for k in range(n % p or p, K_MAX + 1, p):
            hit[k].append(p)
    for k in range(1, K_MAX + 1):
        q, t, factors = n - k, 1, []
        for p in hit[k]:
            e = 0
            while q % p == 0:
                q //= p
                e += 1
            factors.append((p, e))
            t *= e + 1
        if t * (2 if q > 1 else 1) > k + 2:
            return certificate(n, k, factors, "product")
        if 4 * t > k + 2 and four(q):
            return certificate(n, k, factors, "fermat")
    return None


def number(s):
    require(type(s) is str and s.isascii() and s.isdecimal(), "expected decimal n")
    n = int(s)
    require(LO < n <= HI, "n outside search domain")
    return n


def check(cert):
    require(
        type(cert) is dict and set(cert) == {"n", "k", "factors", "rule"},
        "invalid certificate keys",
    )
    n = number(cert["n"])
    k, factors = cert["k"], cert["factors"]
    require(type(k) is int and 1 <= k <= K_MAX, "invalid k")
    require(type(factors) is list, "invalid factors")
    d, t = 1, 1
    for item in factors:
        require(type(item) is list and len(item) == 2, "invalid pair")
        p, e = item
        require(
            type(p) is int
            and type(e) is int
            and 2 <= p <= max(TRIAL, 24**3)
            and 1 <= e <= HI.bit_length(),
            "invalid prime power",
        )
        require(
            gcd(d, p) == 1 and all(p % i for i in range(2, isqrt(p) + 1)),
            "repeated or nonprime base",
        )
        d *= p**e
        t *= e + 1
    m = n - k
    q, rem = divmod(m, d)
    require(rem == 0, "not a divisor")
    if cert["rule"] == "pairs":
        require(d < q, "overlapping paired divisors")
        lower = 2 * t
    else:
        require(gcd(q, d) == 1, "factors not coprime")
        if cert["rule"] == "fermat":
            require(four(q), "invalid compositeness or square test")
            lower = 4 * t
        else:
            require(cert["rule"] == "product", "unknown rule")
            lower = t * (2 if q > 1 else 1)
    require(lower > k + 2, "insufficient divisor count")
    return lower


def bound():
    """Moving larger exponents to smaller primes minimizes each product.
    The minimum for any fixed multiset uses consecutive primes starting at 2.
    Thus all divisor counts up to HI occur in this finite recursion.
    """
    ps = tuple(primes(67))
    count, best, witness = 0, 0, 0

    def visit(i, last, m, t):
        nonlocal count, best, witness
        count += 1
        if t > best:
            best, witness = t, m
        require(i < len(ps), "need more primes")
        for e in range(1, last + 1):
            m *= ps[i]
            if m > HI:
                break
            visit(i + 1, e, m, t * (e + 1))

    visit(0, HI.bit_length(), 1, 1)
    return dict(
        limit=str(HI),
        vectors=count,
        max_tau=best,
        attained_at=str(witness),
        last_shift=best - 3,
    )


def self_test():
    require(
        not four(2) and not four(9) and not four(341) and four(15), "Fermat controls"
    )
    for n in (
        12775179483099273960720,
        15357735954829542193920,
        19408881801098370180600,
    ):
        require(quick(n) is None, "expected Sota CHECK")
        c = fallback(n)
        check(c)
        try:
            check(dict(c, factors=[[4, 1]]))
        except ValueError:
            pass
        else:
            raise ValueError("accepted nonprime factor")
    for n in (LO + 1, LO + 2, HI):
        k, g, rule = quick(n)
        check(certificate(n, k, split(g), rule))
    b = bound()
    require((b["last_shift"], b["vectors"]) == (983037, 144036), "bound mismatch")
    print("PASS")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    for arg in ("--self-test", "--bound", "--check", "--all"):
        mode.add_argument(arg, action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    if args.bound:
        print(json.dumps(bound()))
        return 0
    count = fast = slow = unknown = 0
    for line in sys.stdin:
        count += 1
        if args.check:
            check(json.loads(line))
            continue
        n = number(line.strip())
        result = quick(n)
        if result is not None:
            fast += 1
            if not args.all:
                continue
            k, g, rule = result
            c = certificate(n, k, split(g), rule)
        else:
            c = fallback(n)
            if c is None:
                unknown += 1
                print("UNRESOLVED", n, file=sys.stderr)
                continue
            slow += 1
        check(c)
        print(json.dumps(c, separators=(",", ":")))
    stats = (
        dict(checked=count)
        if args.check
        else dict(total=count, quick=fast, fallback=slow, unresolved=unknown)
    )
    print(json.dumps(stats), file=sys.stderr)
    return 4 if unknown else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ValueError as exc:
        print(f"Invalid input or failed check: {exc}", file=sys.stderr)
        sys.exit(2)
