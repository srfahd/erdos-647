#!/usr/bin/env bash
# Quick audit of already-produced inventories, no CUDA device or GMP required.
set -euo pipefail
mkdir -p build
python3 baseline.py
python3 domain.py build/classes.txt
python3 verify.py --self-test
"${CXX:-c++}" -std=c++17 -O3 confirm.cpp -o build/confirm
for p in 41 43; do
  build/confirm build/classes.txt "$p" 104 200 > "build/expected$p"
done
python3 audit.py
python3 shifts.py
python3 elementary.py >build/factors.json
cmp results/factors.json build/factors.json
python3 test_audit.py
