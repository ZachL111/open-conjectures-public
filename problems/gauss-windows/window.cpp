// Exhaustive finite checks for the Gauss circle second moment at integer radii.
// Build with g++ -std=c++17 -O3 -Wall -Wextra -pedantic window.cpp -o window
// Run with ./window
// These computations illustrate finite windows and do not prove an asymptotic.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <vector>

namespace {
using Real = long double;
using Integer = std::int64_t;
const Real pi = std::acos(-1.0L);

void require(bool condition, const char* message) {
    if (!condition) throw std::runtime_error(message);
}

// Compute beta(3/2) by Euler's alternating-series transform. At level j
// the leading forward difference (with alternating sign) is in [0,1]
// by the integral representation of (2n+1)^(-3/2).
Real beta() {
    constexpr int terms = 80;
    Real a[terms];
    for (int i = 0; i < terms; ++i)
        a[i] = std::pow(2*i + 1.0L, -1.5L);
    Real sum = 0;
    for (int j = 0; j < terms; ++j) {
        sum += std::ldexp(a[0], -j-1);
        for (int i = 0; i+1 < terms-j; ++i) a[i] -= a[i+1];
    }
    return sum;
}

// For g(k) = r_2(k)/4 and s = 3/2, the three Euler products are
// A = sum_j g(j^2) j^(-s), B = sum_k g(k)^2 k^(-s),
// C = sum_j g(j^2)^2 j^(-2s). At a split prime, g(p^a) = a+1.
// For C, the omitted logarithmic tail is bounded by
// sum_{n>10^6} 8 n^(-3)/(1-n^(-3))^2 < 4.01e-12.
// Floating-point calculations below are for numerical comparison only.
Real second_moment() {
    const Real s = 1.5L, z = std::riemann_zeta(s), z3 = std::riemann_zeta(3.0L);
    const Real b = beta();
    const Real A = z*z*b / (z3 * (1 + std::pow(2.0L, -s)));
    const Real B = A*b;
    constexpr int limit = 1000000;
    std::vector<bool> composite(limit+1);
    Real C = z3;
    for (int p = 2; p <= limit; ++p) {
        if (composite[p]) continue;
        if (p <= limit/p)
            for (int k = p*p; k <= limit; k += p) composite[k] = true;
        if (p % 4 == 1) {
            const Real x = 1.0L / (Real(p)*p*p);
            C *= 1 + 8*x/((1-x)*(1-x));
        }
    }
    const Real result = 8*(A*A + B - C)/(pi*pi);
    require(std::abs(result - 12.15465497038L) < 1e-9L,
            "Euler-product reference check failed");
    return result;
}

// Count the origin, four axes and four open quadrants. For increasing
// positive x the largest nonnegative y inside the disk never increases.
Integer lattice_count(Integer n) {
    Integer y = n, quadrant = 0;
    for (Integer x = 1; x <= n; ++x) {
        while (x*x + y*y > n*n) --y;
        quadrant += y;
    }
    return 1 + 4*n + 4*quadrant;
}

Integer brute_count(Integer n) {
    Integer count = 0;
    for (Integer x = -n; x <= n; ++x)
        for (Integer y = -n; y <= n; ++y)
            if (x*x + y*y <= n*n) ++count;
    return count;
}

Real normalized_square(Integer n, Integer count) {
    const Real error = Real(count) - pi*(n*n);
    return error*error / n;
}

void check_small_disks() {
    for (Integer n = 1; n <= 100; ++n) {
        const Integer count = lattice_count(n);
        const Integer brute = brute_count(n);
        require(count == brute, "small-disk count mismatch");
        const Real y = (Real(brute) - pi*Real(n*n)) / std::sqrt(Real(n));
        require(std::abs(normalized_square(n, count) - y*y) <=
                32*std::numeric_limits<Real>::epsilon()*(1 + y*y),
                "normalization mismatch");
    }
}

int scan(int T, Real reference) {
    const int H = int(std::sqrt(Real(T)));
    require(H*H <= T && (H+1)*(H+1) > T, "incorrect window length");
    std::vector<Real> values;
    for (int n = T; n <= 2*T; ++n)
        values.push_back(normalized_square(n, lattice_count(n)));
    require(int(values.size()) == T+1, "incorrect number of radii");
    const Real total = std::accumulate(values.begin(), values.end(), 0.0L);
    const Real average = total/(T+1);
    const Real tolerance = 128*std::numeric_limits<Real>::epsilon()*total;
    Real running = std::accumulate(values.begin(), values.begin()+H, 0.0L);
    Real low = std::numeric_limits<Real>::infinity(), high = -low, worst = -1;
    int first_low = 0, first_high = 0, windows = 0;
    for (int i = 0; i+H <= T+1; ++i) {
        if (i) running += values[i+H-1] - values[i-1];
        const Real direct = std::accumulate(values.begin()+i, values.begin()+i+H, 0.0L);
        require(std::abs(running-direct) <= tolerance, "rolling sum mismatch");
        const Real mean = running/H;
        if (mean < low) { low = mean; first_low = T+i; }
        if (mean > high) { high = mean; first_high = T+i; }
        worst = std::max(worst, std::abs(mean-reference));
        ++windows;
    }
    require(windows == T-H+2, "incorrect number of windows");
    require(worst == std::max(std::abs(low-reference), std::abs(high-reference)),
            "extreme deviation mismatch");
    std::cout << T << ' ' << H << ' ' << windows << ' ' << average << ' '
              << low << ' ' << first_low << ' ' << high << ' ' << first_high
              << ' ' << worst << '\n';
    return windows;
}
} // namespace

int main() {
    try {
        check_small_disks();
        const Real reference = second_moment();
        std::cout << std::fixed << std::setprecision(10)
                  << "Brute-force counts and normalization passed for n = 1..100.\n"
                  << "Reference second moment (approximate) = " << reference << '\n'
                  << "Dyadic ranges [T,2T] and windows [start,start+H-1] are inclusive.\n"
                  << "Worst deviation is the largest absolute difference from the reference.\n"
                  << "T H windows dyadic_mean minimum min_start maximum max_start worst_deviation\n";
        int checked = 0;
        for (int T : {256, 1024, 2027, 4096, 16384}) checked += scan(T, reference);
        std::cout << "Direct summation agreed for all " << checked << " windows.\n";
    } catch (const std::exception& error) {
        std::cerr << "Check failed: " << error.what() << '\n';
        return 1;
    }
}
