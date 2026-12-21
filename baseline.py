"""Reconstruct the search domain independently of the GPU algorithm.

Run with Python 3.9+. Only the standard library is needed. The assumptions
are the original R110 parameters, n > 10**19 and blocks of width 10**20.
"""

from math import gcd, lcm, prod
from collections import Counter

M, W = 360360, 118864
D = M * W
P = (29, 31, 37)
S = W * prod(P)
U = 10**19
WIDTH = 10 * U


def require(condition):
    if not condition:
        raise ValueError("arithmetic consistency check failed")


def divisor_counts(factors):
    """Build the divisor -> tau(divisor) table by a product of prime powers."""
    counts = {1: 1}
    for p, exponent in factors:
        counts = {
            d * p**j: t * (j + 1)
            for d, t in counts.items()
            for j in range(exponent + 1)
        }
    return counts


def verify_gate(counts):
    # If n is divisible by m, but n = r mod p, seek a k such that
    # lcm(k,p) divides n-k and has enough divisors to exclude n.
    m = 1
    total = 0
    for p in (2, 4, 3, 8, 5, 9, 7, 11, 13):
        for r in range(1, p):
            if r % gcd(m, p):
                continue
            total += 1
            require(
                any(
                    m % k == 0
                    and k % p == r
                    and lcm(k, p) ** 2 < U - k
                    and 2 * counts[lcm(k, p)] > k + 2
                    for k in range(1, 25)
                )
            )
        m = lcm(m, p)
    require(m == M and total == 39)
    print(f"Gate conditions: {total}")


def affected(d, threshold, max_k):
    # Solve M*r = k mod d. This procedure does not compute gcd(M*r-k,D).
    g = gcd(M, d)
    modulus = d // g
    inverse = pow(M // g, -1, modulus)
    for k in range(g, min(threshold - 2, max_k + 1), g):
        first = (k // g * inverse) % modulus
        yield k, range(first, W, modulus)


def main():
    counts = divisor_counts(
        ((2, 7), (3, 2), (5, 1), (7, 1), (11, 1), (13, 1), (17, 1), (19, 1), (23, 1))
    )
    require(max(counts) == D and (2070 * 1021) ** 2 < U - 168)
    verify_gate(counts)
    alive = set(range(W))
    for d, t in counts.items():
        if d * d < U - 168:
            for _, residues in affected(d, 2 * t, 168):
                alive.difference_update(residues)
    targets = {r: set() for r in alive}
    for d, t in counts.items():
        if d <= 2070:
            for k, residues in affected(d, 4 * t, 120):
                for r in residues:
                    if r in alive:
                        targets[r].add(k)
    # The Chinese remainder theorem makes these three choices independent.
    require(all(gcd(p, D) == 1 for p in P))
    lifts = sum(
        prod(p - len({k % p for k in ks}) for p in P) for ks in targets.values()
    )
    print(f"Residues: {len(alive)}, CRT lifts: {lifts}")
    print(
        f"Number of offsets per row: {sorted(Counter(map(len, targets.values())).items())}"
    )
    require(len(alive) == 2346 and lifts == 7305303)
    # Every congruence class mod S starts within the first S slots.
    # After q complete words the remainder covers at least one such start.
    for width in (WIDTH // M, (WIDTH + M - 1) // M):
        q, tail = divmod(width, 64 * S)
        require(tail >= S)
        words = (q + 1) * lifts
        require(words == 8013917391)
        print(f"Width {width}: {q} full words, tail {tail}, total {words} words")


if __name__ == "__main__":
    main()
