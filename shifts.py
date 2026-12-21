"""Find a small support for all finite exclusion rules, separately from the scanner."""

from domain import M, W, K, divisor_counts, U
from math import gcd, lcm
from verify import FAST, require
import json
from pathlib import Path


def main():
    marks = {
        int(k)
        for row in Path("build/classes.txt").read_text().splitlines()
        for k in row.split()[1:]
    }
    require(len(marks) == 80, "wrong support")
    shifts = (
        marks
        | set(FAST)
        | {
            json.loads(row)["k"]
            for row in Path("results/proofs.jsonl").read_text().splitlines()
        }
    )
    counts = divisor_counts(
        ((2, 7), (3, 3), (5, 2), (7, 1), (11, 1), (13, 1), (17, 1), (19, 1), (23, 1))
    )
    q = 1
    for p in (2, 4, 3, 8, 5, 9, 7, 11, 13):
        for r in range(1, p):
            if r % gcd(q, p):
                continue
            ks = [
                k
                for k in range(1, 25)
                if q % k == 0 and k % p == r and 2 * counts[lcm(k, p)] > k + 2
            ]
            if not set(ks) & shifts:
                shifts.add(ks[0])
        q = lcm(q, p)
    require(q == M, "period")
    ok = bytearray([1]) * W
    hits = {}
    for d, tau in counts.items():
        if d * d >= 10 * U - K:
            continue
        g = gcd(M, d)
        period = d // g
        inv = pow(M // g, -1, period)
        for k in range(g, min(2 * tau - 2, K + 1), g):
            rs = range(k // g * inv % period, W, period)
            if k in shifts:
                ok[rs.start :: rs.step] = bytes(len(rs))
            else:
                hits.setdefault(k, []).append(rs)
    for k in sorted(hits):
        if any(any(ok[rs.start :: rs.step]) for rs in hits[k]):
            shifts.add(k)
            for rs in hits[k]:
                ok[rs.start :: rs.step] = bytes(len(rs))
    require(
        [i for i, b in enumerate(ok) if b]
        == [
            int(line.split()[0])
            for line in Path("build/classes.txt").read_text().splitlines()
        ],
        "wrong survivor set",
    )
    require(len(shifts) == 80, "shifts outside the advertised support")
    print(len(shifts), sorted(shifts))


if __name__ == "__main__":
    main()
