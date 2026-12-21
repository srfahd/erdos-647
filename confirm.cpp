// Independent domain reconstruction for Erdos 647. Requires C++17 and
// __uint128_t. Usage: ./confirm647 build/classes.txt [41|43 [104 200]]
// Endpoints are in units of 10^21. Output: r lifts words positions.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

using U = std::uint64_t;
using Z = __uint128_t;
constexpr U M = 360360, W = 1782960, D = M * W, K = 1200, B = 90000000;
constexpr Z unit = Z(1000000000000000000ULL) * 1000;
static_assert(Z(B) * B * 1021 * 1021 < 10 * unit - K);
struct Limits {
  U kill = 0, mark = 0;
};

U tau(U d) {
  U answer = 1;
  for (U p = 2; p * p <= d; ++p) {
    U factor = 1;
    while (d % p == 0) {
      ++factor;
      d /= p;
    }
    answer *= factor;
  }
  return d == 1 ? answer : answer * 2;
}

// For each g | D find the largest usable divisor counts by direct comparison.
std::unordered_map<U, Limits> limits() {
  std::vector<U> divs;
  for (U x = 1; x * x <= D; ++x)
    if (D % x == 0) {
      divs.push_back(x);
      if (x != D / x)
        divs.push_back(D / x);
    }
  std::unordered_map<U, Limits> out;
  for (U d : divs) {
    U t = tau(d);
    for (U g : divs)
      if (g % d == 0) {
        auto &b = out[g];
        if (Z(d) * d < 10 * unit - K)
          b.kill = std::max(b.kill, 2 * t);
        if (d <= B)
          b.mark = std::max(b.mark, 4 * t);
      }
  }
  return out;
}

// CRT basis for modulus q inside S.
U basis(U q, U S) {
  for (U h = S / q; h < S; h += S / q)
    if (h % q == 1)
      return h;
  throw std::runtime_error("CRT moduli not coprime");
}

int main(int argc, char **argv) try {
  if (argc != 2 && argc != 3 && argc != 5)
    throw std::runtime_error("usage: confirm647 classes.txt [41|43 [104 200]]");
  U last = argc >= 3 ? std::stoull(argv[2]) : 41;
  U a = argc == 5 ? std::stoull(argv[3]) : 104;
  U b = argc == 5 ? std::stoull(argv[4]) : 200;
  if ((last != 41 && last != 43) || a < 10 || a >= b || b > 200)
    throw std::runtime_error("invalid arguments");
  std::ifstream input(argv[1]);
  if (!input)
    throw std::runtime_error("cannot open classes");
  const auto table = limits();
  const std::array<U, 4> primes{29, 31, 37, last};
  const U S = W * 29 * 31 * 37 * last, base = basis(W, S);
  const U first = a * unit / M + 1, width = b * unit / M - first + 1;
  const U whole = width / S, tail = width % S;
  U rows = 0, lifts = 0, words = 0, positions = 0;
  std::string line;
  for (U r = 0; r < W; ++r) {
    std::vector<U> ks;
    U k;
    for (k = 1; k <= K; ++k) {
      const auto &lim = table.at(std::gcd(D, D + M * r - k));
      if (k + 2 < lim.kill)
        break;
      if (k + 2 < lim.mark)
        ks.push_back(k);
    }
    if (k <= K)
      continue;
    ++rows;
    std::ostringstream reconstructed;
    reconstructed << r;
    for (U j : ks)
      reconstructed << " " << j;
    if (!std::getline(input, line) || line != reconstructed.str())
      throw std::runtime_error("disagreement at row " + std::to_string(rows));

    // Number of CRT residues and number in the incomplete final period.
    std::array<std::vector<U>, 4> choices;
    U count = 1;
    for (unsigned i = 0; i < 4; ++i) {
      U p = primes[i], e = basis(p, S);
      bool excluded[43] = {};
      for (U j : ks)
        excluded[j % p] = true;
      for (U v = 0; v < p; ++v)
        if (!excluded[M * v % p])
          choices[i].push_back(v * e % S);
      count *= choices[i].size();
    }
    U initial = (base * r % S + S - first % S) % S;
    U extra = 0;
    for (U x : choices[0])
      for (U y : choices[1])
        for (U z : choices[2]) {
          U offset = (initial + x + y + z) % S;
          for (U t : choices[3]) {
            U d = offset + t;
            if (d >= S)
              d -= S;
            extra += d < tail;
          }
        }
    U pos = whole * count + extra;
    U packed = ((whole + 63) / 64) * count + (whole % 64 == 0 ? extra : 0);
    std::cout << r << ' ' << count << ' ' << packed << ' ' << pos << '\n';
    lifts += count;
    words += packed;
    positions += pos;
  }
  if (std::getline(input, line) || !input.eof() || rows != 24789 ||
      !std::cout.flush())
    throw std::runtime_error("wrong row count or I/O error");
  std::cerr << "rows " << rows << " lifts " << lifts << " words " << words
            << " positions " << positions << '\n';
  return 0;
} catch (const std::exception &e) {
  std::cerr << e.what() << '\n';
  return 1;
}
