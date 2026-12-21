"""Reconcile both inventories, independently derived domains and ALL certificates."""

import argparse
import json
from pathlib import Path
from verify import check, number, require
from domain import W, U, M

MASK = (1 << 64) - 1


def read_log(path, expected, p):
    lines = iter(path.read_text().splitlines())
    totals = [0] * 4
    stats, pending, checks = {}, [], []
    for line in expected.read_text().splitlines():
        r, lifts, words, positions = map(int, line.split())
        data = next(lines)
        while data.startswith("CHECK "):
            n = number(data[6:])
            require(
                104 * U < n <= 200 * U and n % (M * W) == M * r, "wrong CHECK domain"
            )
            pending.append(n)
            data = next(lines)
        z = list(map(int, data.split()))
        require(z[:4] == [r, lifts, words, positions], f"domain mismatch at {r}")
        count, s, sq = z[4:]
        require(
            len(pending) <= count <= positions and 0 <= s <= MASK and 0 <= sq <= MASK,
            "bad row",
        )
        require(r not in stats, "repeated row")
        stats[r] = (count, s, sq)
        for i in range(4):
            totals[i] += z[i + 1]
        checks.extend(pending)
        pending.clear()
    require(
        len(stats) == 24789 and len(set(checks)) == len(checks),
        "incomplete or duplicate data",
    )
    end = "END " + " ".join(map(str, [104, 200, p, len(stats), *totals, len(checks)]))
    require(next(lines) == end and next(lines, None) is None, "wrong trailer")
    print(end)
    return stats, checks


def audit(results, build):
    runs = [
        read_log(results / f"r{p}.txt", build / f"expected{p}", p) for p in (41, 43)
    ]
    require(runs[0] == runs[1], "the two runs disagree")
    certificates = [
        json.loads(s) for s in (results / "proofs.jsonl").read_text().splitlines()
    ]
    require(
        [number(c["n"]) for c in certificates] == runs[0][1],
        "missing, extraneous or out-of-order proofs",
    )
    for cert in certificates:
        check(cert)
    print(f"PASS: both partitions, all {len(certificates)} fallback certificates")


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--results", type=Path, default=Path("results"))
    args.add_argument("--build", type=Path, default=Path("build"))
    a = args.parse_args()
    audit(a.results, a.build)
