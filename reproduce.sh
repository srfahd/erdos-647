#!/usr/bin/env bash
# Full replay. Keep the published results untouched.
set -euo pipefail
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-12}
bash check.sh
nvcc -arch="${ARCH:-sm_89}" -O3 -std=c++17 -Xcompiler=-fopenmp sieve.cu -lgmp -o build/sieve
replay=$(mktemp -d build/replay.XXXXXX)
echo "$replay"
run() {
  local code=0
  build/sieve "$@" || code=$?
  if [[ $code != 0 && $code != 4 ]]; then exit "$code"; fi
}
sed -n '5298p' build/classes.txt > "$replay/one"
run "$replay/one" 12 13 41 1 > "$replay/control.txt"
cmp results/control.txt "$replay/control.txt"
for p in 41 43; do
  run build/classes.txt 104 200 "$p" 0 > "$replay/r$p.txt"
  cmp "results/r$p.txt" "$replay/r$p.txt"
done
awk '$1 == "CHECK" {print $2}' "$replay/r41.txt" | python3 verify.py --all > "$replay/proofs.jsonl"
python3 audit.py --results "$replay"
