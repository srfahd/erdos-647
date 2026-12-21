from baseline import *


def profile(a, b, c, f):
    W = 2**a * 3**b * 5**c * 7**f * 17 * 19 * 23
    counts = divisor_counts(
        (
            (2, 3 + a),
            (3, 2 + b),
            (5, 1 + c),
            (7, 1 + f),
            (11, 1),
            (13, 1),
            (17, 1),
            (19, 1),
            (23, 1),
        )
    )

    def hits(d, t):
        g = gcd(M, d)
        period = d // g
        inv = pow(M // g, -1, period)
        for k in range(g, t - 2, g):
            yield k, range(k // g * inv % period, W, period)

    alive = bytearray([1]) * W
    for d, t in counts.items():
        if d * d < 10**22 - 500000:
            for _, rs in hits(d, 2 * t):
                alive[rs.start :: rs.step] = bytes(len(rs))
    targets = {r: set() for r, alive1 in enumerate(alive) if alive1}
    for d, t in counts.items():
        if d <= 90000000:
            for k, rs in hits(d, 4 * t):
                for r in rs:
                    if alive[r]:
                        targets[r].add(k)
    vals = list(targets.values())

    def num(p, ks):
        return p - len({k % p for k in ks})

    print(a, b, c, f, W, len(vals), max(map(max, vals)), min(map(len, vals)), end=" ")
    w = W
    pr = [
        29,
        31,
        37,
        41,
        43,
        47,
        53,
        59,
        61,
        67,
        71,
        73,
        79,
        83,
        89,
        97,
        101,
        103,
        107,
        109,
        113,
        127,
        131,
        137,
        139,
        149,
        151,
        157,
        163,
        167,
        173,
        179,
        181,
        191,
        193,
        197,
        199,
    ]
    q = [1] * len(vals)
    for p in pr:
        w *= p
        q = [v * num(p, ks) for v, ks in zip(q, vals)]
        if p in [37, 41, 43, 47, 199]:
            print(p, "%.2g" % (sum(q) / w * 9.6e22 / M / 64), "%.1e" % sum(q), end=" ")
    print(flush=True)


for args in [
    (4, 0, 0, 0),
    (3, 1, 0, 0),
    (4, 1, 0, 0),
    (3, 1, 1, 0),
    (4, 1, 1, 0),
    (5, 1, 1, 0),
    (3, 2, 1, 0),
    (3, 1, 0, 1),
    (3, 1, 1, 1),
]:
    profile(*args)
