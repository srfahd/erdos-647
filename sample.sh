#!/usr/bin/env bash
# Verify selected high-risk rows locally, using native remainders in place of
# the GPU reciprocal. Compile on an LP64 host with GMP development headers.
set -euo pipefail
mkdir -p build
gmp=()
if command -v brew >/dev/null; then
  gmp=(-I"$(brew --prefix gmp)/include" -L"$(brew --prefix gmp)/lib")
fi
"${CXX:-c++}" -std=c++17 -x c++ -DHOST -O3 "${gmp[@]}" sieve.cu -lgmp -o build/host
python3 domain.py build/classes.txt >/dev/null
python3 - <<'PY'
from pathlib import Path
lines=Path("results/r41.txt").read_text().splitlines()
rows=[l for l in lines if l[0].isdigit()]
wanted={int(rows[i].split()[0]) for i in [0,1,12394,-1]}
wanted.add(int(next(lines[i+1] for i,l in enumerate(lines) if l.startswith('CHECK') and lines[i+1][0].isdigit()).split()[0]))
def save(path,rows):
    Path("build/"+path).write_text("".join(l+"\n" for l in rows))
save("subset", [s for s in Path("build/classes.txt").read_text().splitlines() if int(s.split()[0]) in wanted])
save("comparison", [s for s in rows if int(s.split()[0]) in wanted])
save("known",Path("build/classes.txt").read_text().splitlines()[5297:5298])
PY
rc=0
build/host build/known 12 13 41 1 >build/control || rc=$?
test "$rc" = 4
cmp build/control results/control.txt
rc=0
build/host build/subset 104 200 41 5 >build/host.out || rc=$?
test "$rc" = 4
grep '^[0-9]' build/host.out | cmp - build/comparison
grep '^CHECK ' build/host.out | cmp - <(grep '^CHECK ' results/r41.txt | head -n 1)
echo "Host control and five sampled production rows match."
