// Exact two-prime terminal test, using all integers coprime to a small wheel.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <string>
#include <stdexcept>
using u64 = std::uint64_t;
using wide = unsigned __int128;
static constexpr unsigned wheel = 2 * 3 * 5 * 7 * 11 * 13;
static constexpr unsigned B = 13860;
static std::array<u64, B> mark{};
static std::array<unsigned, wheel> skip{};
static void require(bool ok) {
    if (!ok) throw std::runtime_error("input or arithmetic bound failed");
}

// Check the bound after each digit so reading cannot overflow.
static wide integer(const std::string& token) {
    wide x = 0;
    for (char c : token) {
        require(c >= '0' && c <= '9');
        x = x*10 + (c-'0');
        require(x < (wide{1} << 83));
    }
    return x;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    unsigned distance = 1;
    for (unsigned i = wheel; i > 0; --i) {
        if (i%2 && i%3 && i%5 && i%7 && i%11 && i%13) distance = 0;
        skip[i-1] = ++distance;
    }
    for (unsigned i = 0; i < wheel; ++i) {
        require(skip[i] > 0);
        for (unsigned k = 1; k < skip[i]; ++k) {
            unsigned n = i+k;
            require(n%2 == 0 || n%3 == 0 || n%5 == 0 || n%7 == 0 || n%11 == 0 || n%13 == 0);
        }
    }
    std::string a, b;
    u64 last, count, row = 0, attempts = 0, maxp = 0, hits = 0;
    while (std::cin >> a >> b >> last >> count) {
        const wide m = integer(a), S = integer(b);
        if (m == 0) {
            require(S == row && last == 0 && count == 0);
            std::cout << "Terminal rows " << row << ", candidates " << attempts
                      << ", largest bound " << maxp << ", hits " << hits << '\n';
            return hits == 0 ? 0 : 1;
        }
        ++row;
        require(m < (wide{1} << 82) && S < 2*m && S > B && last > 13 && last < (u64{1} << 62));
        require(count > 0 && count < B);
        u64 low = B, high = 0;
        for (u64 i=0; i<count; ++i) {
            u64 e;
            require(bool(std::cin >> e) && e>0 && e<B);
            mark[e] = row;
            low = std::min(low,e);
            high = std::max(high,e);
        }
        const wide d = 2*m-S;
        require(4*m/d < (wide{1} << 40));
        const u64 upper = u64(4*m/d);
        maxp = std::max(maxp,upper);
        u64 p = std::max(last, u64(S/d));
        for (p += skip[p%wheel]; p <= upper; p += skip[p%wheel]) {
            ++attempts;
            const wide f = d*p-S; // d*p <= 4*m.
            const wide next = wide(S)*(p+1);
            wide e = next % f;
            if (e < low && f > high) continue;
            while (e <= high) {
                if (mark[u64(e)] == row && next-e > wide(f)*p) {
                    std::cerr << "Possible hit row " << row << " m " << a
                              << " p " << p << " e " << u64(e) << '\n';
                    ++hits;
                }
                if (f > high-e) break;
                e += f;
            }
        }
    }
    throw std::runtime_error("missing end-of-stream check");
}
