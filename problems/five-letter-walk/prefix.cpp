// Exact first pass. Send the standard output to finish.py.
// The file word.txt supplies the cyclic morphism. Compile with C++17 and
// a compiler that implements the signed integer type __int128.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <string>
#include <utility>
#ifdef NDEBUG
#error "This computation uses assertions. Compile without -DNDEBUG."
#endif

namespace {
using Int = std::int64_t;
using Wide = __int128;
constexpr int L = 133;
constexpr int D = 6;
constexpr Int B = 1000;
constexpr Int E = 102;
constexpr Int Q = 48; // Bound on the absolute value of a projection coordinate.
std::string word;

struct Vector {
    Int x[5]{};
    Vector operator+(const Vector &q) const {
        Vector y;
        for (int j = 0; j < 5; j++) y.x[j] = x[j] + q.x[j];
        return y;
    }
    Vector operator-(const Vector &q) const {
        Vector y;
        for (int j = 0; j < 5; j++) y.x[j] = x[j] - q.x[j];
        return y;
    }
    Vector operator*(Int k) const {
        Vector y;
        for (int j = 0; j < 5; j++) y.x[j] = x[j] * k;
        return y;
    }
    Vector rotate(int k) const {
        Vector y;
        for (int j = 0; j < 5; j++) y.x[(j + k) % 5] = x[j];
        return y;
    }
    Int dot(const Vector &q) const {
        Int a = 0;
        for (int j = 0; j < 5; j++) a += x[j] * q.x[j];
        return a;
    }
    Int square() const { return dot(*this); }
};

// prefix[z][i] counts the result of applying the morphism z times to
// the length-i prefix of word. gain[z] bounds expansion of centered vectors.
Vector prefix[D + 1][L + 1];
Int power[D + 1], gain[D + 1], radius[L][L + 1], slope[D + 1];
Int rootTable[5 * Q * Q + 1];
Int priority[L + 1];
// A successful box must also certify the quantitative margin.
// At d <= 6 the projection norm is at most 108.
Wide threshold[D + 1];
Int calls[D + 1]{}, unresolved = 0;

Vector inflate(const Vector &q) {
    Vector y;
    for (int j = 0; j < 5; j++) y = y + prefix[0][L].rotate(j) * q.x[j];
    return y;
}

Int ceilRoot(Int n) {
    assert(n >= 0);
    Int low = 0, high = 1;
    while (high * high < n) high *= 2;
    while (low < high) {
        Int mid = (low + high) / 2;
        if (mid * mid >= n) high = mid;
        else low = mid + 1;
    }
    return low;
}

int letter(int j) { return word[j] - '0'; }

void initialize() {
    std::cin >> word;
    assert(word.size() == L && letter(0) == 0 && letter(L - 1) == 0);
    for (int j = 0; j < L; j++) {
        assert(0 <= letter(j) && letter(j) < 5);
        assert(!j || letter(j) != letter(j - 1));
        prefix[0][j + 1] = prefix[0][j];
        prefix[0][j + 1].x[letter(j)]++;
    }
    for (Int n = 0; n <= 5 * Q * Q; n++) rootTable[n] = ceilRoot(n);

    for (int i = 0; i < L; i++) for (int j = i + 1; j <= L; j++) {
        Int square = 0;
        for (int k = i + 1; k < j; k++) {
            Vector v = (prefix[0][k] - prefix[0][i]) * (j - i)
                     - (prefix[0][j] - prefix[0][i]) * (k - i);
            square = std::max(square, v.square());
        }
        radius[i][j] = E + (ceilRoot(square * B * B) + j - i - 1) / (j - i);
        assert(radius[i][j] < 134000);
    }
    assert(radius[0][L] <= 46 * E);

    Wide scale = 4;
    for (int j=0; j<22; ++j) scale *= 10;
    Wide numerator = Wide(108)*B*L*L;
    for (int d=0; d<=D; ++d) {
        threshold[d] = numerator/scale;
        if (d < D) numerator *= 48*L;
    }
    power[0] = gain[0] = 1;
    slope[0] = 540;
    for (int d = 1; d <= D; d++) {
        power[d] = L * power[d - 1];
        gain[d] = 48 * gain[d - 1];
        slope[d] = 46 * slope[d - 1] / L;
        for (int j = 0; j <= L; j++) prefix[d][j] = inflate(prefix[d - 1][j]);
    }

    // Only a subdivision heuristic. This weights an interval of width
    // h by approximately 10 h^(4/5) before rescaling.
    for (Int h = 1; h <= L; h++) {
        Int s = 1;
        while (s * s * s * s * s < 100000 * h * h * h * h) s++;
        priority[h] = s;
    }
}

struct Point { Int t; Vector p; };

// Endpoints have integral times and counts after d simultaneous expansions.
// The current arc spells word[l..r) rotated by b, inflated z more times.
struct Arc {
    Point p[2];
    int l, r, z, b;
    Int left() const { return p[0].t; }
    Int right() const { return p[1].t; }
    Int error() const { return radius[l][r] * gain[z]; }
    Int weight() const { return priority[r - l] * gain[z]; }
    Arc expand() const {
        return {{{L * left(), inflate(p[0].p)}, {L * right(), inflate(p[1].p)}},
                  l, r, z + 1, b};
    }
    bool single() const { return r == l + 1 && z == 0; }

    std::pair<Arc, Arc> split() const {
        int i = l, j = r, m = z, g = b;
        if (j == i + 1) {
            g = (g + letter(i)) % 5;
            --m;
            i = 0;
            j = L;
        }
        assert(0 <= m && m <= D);
        int k = (i + j) / 2;
        Point a{left() + (k - i) * power[m],
                p[0].p + (prefix[m][k] - prefix[m][i]).rotate(g)};
        return {Arc{{p[0], a}, i, k, m, g}, Arc{{a, p[1]}, k, j, m, g}};
    }
};

// Halving tests at the corners use only integral projections. The direction
// is chosen by approximating the collinearity expression at the box center.
Vector direction(const Arc &a, const Arc &b, const Arc &c) {
    const Int x = b.left() + b.right() - a.left() - a.right();
    const Int y = c.left() + c.right() - b.left() - b.right();
    Vector av = a.p[1].p + a.p[0].p;
    Vector bv = b.p[1].p + b.p[0].p;
    Vector cv = c.p[1].p + c.p[0].p;
    Wide f[5], scale = 0;
    for (int i = 0; i < 5; i++) {
        f[i] = Wide(bv.x[i] - av.x[i]) * y - Wide(cv.x[i] - bv.x[i]) * x;
        scale = std::max(scale, f[i] < 0 ? -f[i] : f[i]);
    }
    Vector q;
    if (scale != 0)
        for (int i = 0; i < 5; i++) q.x[i] = Int(Q * f[i] / scale);
    return q;
}

// This test proves that every centered chord of this pair has slope
// below 540/1000 in the original coordinates.
bool smallSlope(const Arc &a, const Arc &b, int d) {
    if (slope[d] == 0 || b.left() <= a.right()) return false;
    for (const Point &u : a.p) for (const Point &v : b.p) {
        Int length = v.t - u.t;
        Wide allowance = Wide(slope[d]) * length - a.error() - b.error();
        if (allowance <= 0) return false;
        Wide square = 0;
        for (int i = 0; i < 5; i++) {
            Wide g = 5 * (v.p.x[i] - u.p.x[i]) - length;
            square += g * g;
        }
        if (B * B * square >= 25 * allowance * allowance) return false;
    }
    return true;
}

bool separated(const Arc &a, const Arc &b, const Arc &c, int d) {
    Vector q = direction(a, b, c);
    Int norm = rootTable[q.square()];
    if (!norm) return false;
    Int r1 = norm * (a.error() + b.error());
    Int r2 = norm * (b.error() + c.error());
    Wide margin = threshold[d] + 1;
    for (const Point &u : a.p) for (const Point &m : b.p) for (const Point &v : c.p) {
        Wide s = Wide(q.dot(m.p - u.p)) * B - r1;
        Wide t = Wide(q.dot(m.p - v.p)) * B - r2;
        Wide score = s * (v.t - m.t) + t * (m.t - u.t);
        if (score <= 0) return false;
        margin = std::min(margin, score);
    }
    assert(margin > threshold[d]);
    return true;
}

void write(const Arc &a) {
    for (auto p : a.p) {
        std::cout << p.t << ' ';
        for (auto x : p.p.x) std::cout << x << ' ';
    }
    std::cout << a.l << ' ' << a.r << ' ' << a.z << ' ' << a.b << ' ';
}

void check(const Arc &a, const Arc &b, const Arc &c, int d) {
    Int unit = power[d];
    Int h = b.right() - a.left(), k = c.right() - b.left();
    if (c.right() - a.left() < unit || c.left() - a.right() > L * unit) return;
    if (Wide(L) * L * std::min(h, k) <= unit) return;
    calls[d]++;
    if (L * h <= unit && smallSlope(b, c, d)) return;
    if (L * k <= unit && smallSlope(a, b, d)) return;
    if (separated(a, b, c, d)) return;

    Int x = b.left() + b.right() - a.left() - a.right();
    Int y = c.left() + c.right() - b.left() - b.right();
    Wide first = Wide(a.weight()) * y;
    Wide middle = Wide(b.weight()) * (x + y);
    Wide last = Wide(c.weight()) * x;
    int choice = first >= std::max(middle, last) ? 0 : middle >= last ? 1 : 2;
    const Arc &chosen = choice == 0 ? a : choice == 1 ? b : c;
    if (chosen.single()) {
        if (d == D) {
            write(a); write(b); write(c);
            std::cout << '\n';
            ++unresolved;
            return;
        }
        Arc x0 = a.expand(), x1 = b.expand(), x2 = c.expand();
        auto [s, t] = (choice == 0 ? x0 : choice == 1 ? x1 : x2).split();
        if (choice == 0) { check(s, x1, x2, d + 1); check(t, x1, x2, d + 1); }
        if (choice == 1) { check(x0, s, x2, d + 1); check(x0, t, x2, d + 1); }
        if (choice == 2) { check(x0, x1, s, d + 1); check(x0, x1, t, d + 1); }
    } else {
        auto [s, t] = chosen.split();
        if (choice == 0) { check(s, b, c, d); check(t, b, c, d); }
        if (choice == 1) { check(a, s, c, d); check(a, t, c, d); }
        if (choice == 2) { check(a, b, s, d); check(a, b, t, d); }
    }
}

void sweep() {
    std::set<std::string> seen;
    for (int step = 1; step < 5; step++) {
        Arc unit[2 * L];
        Vector p;
        for (int j = 0; j < 2 * L; j++) {
            int s = (letter(j % L) + step * (j / L)) % 5;
            Vector q = p;
            q.x[s]++;
            unit[j] = Arc{{{j, p}, {j + 1, q}}, 0, 1, 0, s};
            p = q;
        }
        for (int j = 0; j < L; j++) {
            std::string factor;
            for (int h = j; h < std::min(2 * L, j + L + 2); h++) {
                int symbol = (letter(h % L) - letter(j) + step * (h / L) + 5) % 5;
                factor += char('0' + symbol);
                if (!seen.insert(factor).second) continue;
                for (int i = j; i <= h; i++) check(unit[j], unit[i], unit[h], 0);
            }
        }
    }
    std::cerr << "Distinct normalized factors " << seen.size() << "\nBoxes by depth";
    for (Int n : calls) std::cerr << ' ' << n;
    std::cerr << "\nBoxes for finish.py " << unresolved << '\n';
    std::cout << "END " << unresolved << '\n';
    std::cout.flush();
    assert(std::cout);
}
} // namespace

int main() {
    std::ios::sync_with_stdio(false);
    initialize();
    sweep();
}
