"""Enumerate allowed classes and shifts by solving linear congruences."""

from math import gcd, prod
from collections import Counter
import sys
from baseline import M, divisor_counts, verify_gate, require

W = 16 * 3 * 5 * 17 * 19 * 23
D = M * W
K = 1200
B = 90_000_000
U = 10**21


def compute():
    counts = divisor_counts(
        ((2, 7), (3, 3), (5, 2), (7, 1), (11, 1), (13, 1), (17, 1), (19, 1), (23, 1))
    )
    verify_gate(counts)
    require(max(counts) == D and (B * 1021) ** 2 < U * 10 - K)

    def hits(d, threshold):
        g = gcd(M, d)
        period = d // g
        inv = pow(M // g, -1, period)
        for k in range(g, min(threshold - 2, K + 1), g):
            yield k, range(k // g * inv % period, W, period)

    alive = bytearray([1]) * W
    for d, tau in counts.items():
        if d * d < U * 10 - K:
            for _, r in hits(d, 2 * tau):
                alive[r.start :: r.step] = bytes(len(r))
    marks = {i: set() for i, ok in enumerate(alive) if ok}
    for d, tau in counts.items():
        if d <= B:
            for k, rs in hits(d, 4 * tau):
                for r in rs:
                    if alive[r]:
                        marks[r].add(k)
    require(len(marks) == 24789)
    return marks


def report(rows, primes):
    step = W * prod(primes)
    lifts = sum(
        prod(p - len({k % p for k in ks}) for p in primes) for ks in rows.values()
    )
    length = 96 * U // M
    print(
        primes,
        "step",
        step,
        "lifts",
        lifts,
        "words/lift between",
        length // (64 * step),
        "and",
        length // (64 * step) + 1,
    )


if __name__ == "__main__":
    rows = compute()
    print("rows", len(rows), "marks", sorted(Counter(map(len, rows.values())).items()))
    report(rows, [29, 31, 37, 41])
    report(rows, [29, 31, 37, 43])
    if len(sys.argv) == 2:
        with open(sys.argv[1], "w") as f:
            for r, ks in rows.items():
                print(r, *sorted(ks), file=f)
