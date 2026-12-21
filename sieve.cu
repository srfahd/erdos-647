// GPU / CPU search for Erdos 647. See PROOF.md for all elimination rules.
// Compile without nvcc using c++ -x c++ -DHOST for a serial reference.
#include <algorithm>
#include <chrono>
#include <fstream>
#include <gmp.h>
#include <iostream>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <vector>
#ifndef HOST
#include <cuda_runtime.h>
#define BOTH __host__ __device__
#define GPU(x)                                                                 \
  do {                                                                         \
    cudaError_t e = (x);                                                       \
    if (e != cudaSuccess)                                                      \
      throw std::runtime_error(cudaGetErrorString(e));                         \
  } while (0)
#else
#define BOTH
#endif
using namespace std;
using u64 = unsigned long long;
using u128 = __uint128_t;
static_assert(sizeof(unsigned long) == 8);
constexpr u64 M = 360360, W = 1782960;
constexpr u128 UNIT = u128(1000000000000ULL) * 1000000000;
constexpr unsigned CAP = 1u << 22, BATCH = 8192;
struct Param {
  u64 inv;
  unsigned p, start;
};
struct Plan {
  Param params[159];
  int mid;
  u64 step, hi;
};
void check(bool good, const char *s) {
  if (!good)
    throw runtime_error(s);
}
string dec(u128 n) {
  return n >= 10 ? dec(n / 10) + char(48 + n % 10) : string(1, char(48 + n));
}

#ifndef HOST
__constant__ Plan device_plan;
#endif
// The reciprocal always underestimates the quotient by zero or one.
BOTH unsigned index_of(Param a, u64 t) {
#ifdef __CUDA_ARCH__
  u64 q = __umul64hi(t, a.inv);
#else
  return a.start + t % a.p;
#endif
#ifdef __CUDA_ARCH__
  u64 r = t - q * a.p;
  return a.start + unsigned(r >= a.p ? r - a.p : r);
#endif
}
BOTH u64 filter(const Plan &plan, const u64 *bits, u64 first) {
  u64 mask = ~0ULL;
  for (int i = 0; i < plan.mid && mask; i++)
    mask &= bits[index_of(plan.params[i], first)];
  if (mask && plan.hi - first < 63 * plan.step)
    mask &= (1ULL << ((plan.hi - first) / plan.step + 1)) - 1;
  return mask;
}
BOTH bool tail(const Plan &plan, const u64 *bits, u64 t) {
  for (int i = plan.mid; i < 159; i++)
    if (!bits[index_of(plan.params[i], t)])
      return false;
  return true;
}
#ifndef HOST
__global__ void sweep(const u64 *starts, const u64 *bits, unsigned *count,
                      u64 *out) {
  unsigned i = blockDim.x * blockIdx.x + threadIdx.x;
  u64 first = starts[blockIdx.y] + i * (64 * device_plan.step);
  if (first > device_plan.hi)
    return;
  u64 mask = filter(device_plan, bits, first);
  while (mask) {
    u64 t = first + device_plan.step * (__ffsll(mask) - 1);
    if (tail(device_plan, bits, t)) {
      unsigned j = atomicAdd(count, 1);
      if (j < CAP)
        out[j] = t;
    }
    mask &= mask - 1;
  }
}
#endif

// All results from this function are one-sided, including the Fermat test.
struct Test {
  mpz_t q, base, e, res;
  Test() {
    mpz_inits(q, base, e, res, NULL);
    mpz_set_ui(base, 2);
  }
  ~Test() { mpz_clears(q, base, e, res, NULL); }
  bool reject(u64 t) {
    for (unsigned k : {2, 1, 3, 4, 5, 6, 8, 9, 10, 12, 18, 20, 24}) {
      u128 m = u128(M) * t - k;
      unsigned b = k * k * k, g = gcd(unsigned(m % b), b);
      unsigned a = g, tau = 1;
      for (unsigned p = 2; p * p <= a; p++) {
        unsigned power = 1;
        while (a % p == 0) {
          ++power;
          a /= p;
        }
        tau *= power;
      }
      if (a > 1)
        tau *= 2;
      if (2 * tau > k + 2 && u128(g) * g < m)
        return true;
      if (4 * tau <= k + 2)
        continue;
      u128 co = m / g;
      if (co <= 2 || gcd(unsigned(co % g), g) != 1)
        continue;
      mpz_import(q, 1, 1, sizeof(co), 0, 0, &co);
      if (mpz_perfect_square_p(q))
        continue;
      mpz_sub_ui(e, q, 1);
      mpz_powm(res, base, e, q);
      if (mpz_cmp_ui(res, 1))
        return true;
    }
    return false;
  }
};

int main(int argc, char **argv) try {
  check(argc == 6,
        "usage: sieve classes.txt low high lastPrime rowLimit (0 for all)");
  const int a = stoi(argv[2]), b = stoi(argv[3]), last = stoi(argv[4]),
            limit = stoi(argv[5]);
  check(a >= 10 && a < b && b <= 200 && b - a <= 96 &&
            (last == 41 || last == 43) && limit >= 0,
        "range");
  const u64 lo = a * UNIT / M + 1, hi = b * UNIT / M,
            step = W * 29 * 31 * 37 * last;
  const unsigned width = (hi - lo) / (64 * step) + 1;
  const unsigned blocks = (width + 127) / 128;
  check(blocks * 128ULL * 64 * BATCH < (1ULL << 32), "counter width");
  Plan plan{};
  plan.step = step;
  plan.hi = hi;
  unsigned size = 0, np = 0;
  for (unsigned p = 41; p <= 1021; p++) {
    if (p == unsigned(last))
      continue;
    unsigned f = 2;
    while (f * f <= p && p % f)
      f++;
    if (f * f <= p)
      continue;
    check(np < 159, "prime count overflow");
    plan.params[np++] = {u64((u128(1) << 64) / p), p, size};
    size += p;
    if (p <= 151)
      plan.mid++;
  }
  check(np == 159, "prime count");
#ifndef HOST
  u64 *ds, *db, *dout;
  unsigned *dc;
  GPU(cudaMalloc(&ds, BATCH * 8));
  GPU(cudaMalloc(&db, size * 8));
  GPU(cudaMalloc(&dout, CAP * 8));
  GPU(cudaMalloc(&dc, 4));
  GPU(cudaMemcpyToSymbol(device_plan, &plan, sizeof(plan)));
#endif
  ifstream file(argv[1]);
  check(bool(file), "classes file");
  vector<u64> bits(size);
  auto begin = chrono::steady_clock::now();
  string line;
  u64 lifts = 0, words = 0, pos = 0, passed = 0, left = 0, prev = 0;
  int rows = 0;
  while ((!limit || rows < limit) && getline(file, line)) {
    istringstream in(line);
    u64 r;
    check(bool(in >> r) && r < W && (!rows || r > prev), "class order");
    prev = r;
    vector<unsigned> marks;
    unsigned k;
    while (in >> k) {
      check(k >= 1 && k <= 1200, "mark range");
      marks.push_back(k);
    }
    check(in.eof() && marks.size() >= 14 && marks.size() <= 29, "mark list");
    vector<u64> starts{r};
    u64 period = W;
    for (unsigned p : {29u, 31u, 37u, unsigned(last)}) {
      vector<bool> ok(p, true);
      for (auto j : marks)
        ok[j % p] = false;
      vector<u64> next;
      next.reserve(starts.size() * p);
      for (auto root : starts)
        for (u64 t = root; t < period * p; t += period)
          if (ok[t * M % p])
            next.push_back(t);
      starts.swap(next);
      period *= p;
    }
    check(period == step, "CRT");
    u64 wc = 0, pc = 0;
    for (auto &t : starts) {
      t = lo + (step + t - lo % step) % step;
      check(t <= hi, "interval too small");
      wc += (hi - t) / (64 * step) + 1;
      pc += (hi - t) / step + 1;
    }
    for (int i = 0; i < 159; i++) {
      auto h = plan.params[i];
      unsigned p = h.p;
      // Direct residue table indexed by t (not by n).
      auto tab = bits.data() + h.start;
      fill(tab, tab + p, 1ULL);
      unsigned inv = 1;
      while ((M * inv) % p != 1)
        ++inv;
      for (auto j : marks)
        tab[j * inv % p] = 0;
      if (i < plan.mid) {
        // Fill high bits by doubling the valid span at each iteration.
        for (unsigned m = 1; m < 64; m *= 2) {
          unsigned off = m * step % p;
          for (unsigned j = 0; j < p; j++)
            tab[j] |= (tab[(j + off) % p] & ((1ULL << m) - 1)) << m;
        }
      }
    }
    vector<u64> out;
#ifndef HOST
    GPU(cudaMemcpy(db, bits.data(), 8 * size, cudaMemcpyHostToDevice));
    for (unsigned j = 0; j < starts.size(); j += BATCH) {
      unsigned take = min<unsigned>(BATCH, starts.size() - j);
      GPU(cudaMemcpy(ds, starts.data() + j, take * 8, cudaMemcpyHostToDevice));
      GPU(cudaMemset(dc, 0, 4));
      sweep<<<dim3(blocks, take), 128>>>(ds, db, dc, dout);
      GPU(cudaGetLastError());
      unsigned n;
      GPU(cudaMemcpy(&n, dc, 4, cudaMemcpyDeviceToHost));
      check(n <= CAP, "GPU buffer full");
      auto old = out.size();
      out.resize(old + n);
      if (n)
        GPU(cudaMemcpy(out.data() + old, dout, n * 8, cudaMemcpyDeviceToHost));
    }
#else
    for (auto start : starts)
      for (u64 t = start; t <= hi; t += 64 * step) {
        u64 mask = filter(plan, bits.data(), t);
        while (mask) {
          u64 v = t + step * __builtin_ctzll(mask);
          if (tail(plan, bits.data(), v))
            out.push_back(v);
          mask &= mask - 1;
        }
      }
#endif
    sort(out.begin(), out.end());
    check(adjacent_find(out.begin(), out.end()) == out.end(),
          "repeated output");
    u64 sum = 0, sq = 0, bad = 0;
    vector<unsigned char> live(out.size());
#pragma omp parallel if (out.size() >= 1024) reduction(+ : sum, sq, bad)
    {
      Test test;
#pragma omp for schedule(static)
      for (long i = 0; i < long(out.size()); i++) {
        u64 t = out[i];
        sum += t;
        sq += t * t;
        if (t < lo || t > hi || t % W != r) {
          bad++;
          continue;
        }
        for (auto h : plan.params)
          if (!(bits[h.start + t % h.p] & 1)) {
            bad++;
            break;
          }
        live[i] = !test.reject(t);
      }
    }
    check(!bad, "invalid GPU output");
    for (size_t j = 0; j < out.size(); j++)
      if (live[j]) {
        cout << "CHECK " << dec(u128(out[j]) * M) << '\n';
        left++;
      }
    cout << r << " " << starts.size() << " " << wc << " " << pc << " "
         << out.size() << " " << sum << " " << sq << "\n";
    lifts += starts.size();
    words += wc;
    pos += pc;
    passed += out.size();
    rows++;
    if (rows % 200 == 0 || rows == 24789) {
      cout.flush();
      cerr << rows << " " << words << " words " << passed << " survivors "
           << left << " CHECK "
           << chrono::duration<double>(chrono::steady_clock::now() - begin)
                  .count()
           << " s" << endl;
    }
  }
  check(rows == (limit ? limit : 24789) && !file.bad(), "truncated input");
  if (!limit)
    check(lifts == (last == 41 ? 1486548155 : 1616283814), "lift count");
  cout << "END " << a << " " << b << " " << last << " " << rows << " " << lifts
       << " " << words << " " << pos << " " << passed << " " << left << endl;
  check(bool(cout), "write");
  return left ? 4 : 0;
} catch (const exception &e) {
  cerr << e.what() << endl;
  return 2;
}
