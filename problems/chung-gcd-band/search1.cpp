// Search 1 for odd counterexamples to Conjecture 5.2 of arXiv:2612.11603 (Chung).
// Method: smallest-prime-factor sieve; for each odd n <= N that is not a prime power, with p^e the
// largest prime power <= n and b = n - p^e:
//   * each prime q | n with q != p: Lemma 3.1 of the source; enumerate the j digit-dominated by n - 1
//     in base q in increasing order and look for k = j + 1 with b < k < n - b, gcd(k, n) = 1;
//   * q = p | n: scan the band for k coprime to n with v_p C(n, k) = v_p(n) + 1 (Legendre's formula);
//   * p not dividing n: scan the band for k coprime to n with v_p C(n, k) = 1 (Legendre's formula).
// By Theorem 4.3 of the source (n odd), gcd B1(n) = n p exactly when all three searches succeed.
// Lemma 3.3 of the source uses b(n) <= n/4; the program stops with an error if this fails at a tested n.
// Usage: search1 N    (prints every failure and a summary)
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <numeric>
#include <vector>
using namespace std;
typedef long long ll;

static int legendre(ll n, ll k, ll p) {  // v_p C(n, k)
    int v = 0;
    for (ll pk = p; pk <= n; pk *= p) {
        v += (int)(n / pk - k / pk - (n - k) / pk);
        if (pk > n / p) break;
    }
    return v;
}

int main(int argc, char **argv) {
    ll N = atoll(argv[1]);
    vector<int32_t> spf(N + 1, 0);
    for (ll i = 2; i <= N; i++)
        if (!spf[i])
            for (ll j = i; j <= N; j += i)
                if (!spf[j]) spf[j] = (int32_t)i;
    auto prime_of_pp = [&](ll m) -> ll {  // prime r if m = r^e, else 0
        if (m < 2) return 0;
        ll r = spf[m];
        while (m % r == 0) m /= r;
        return m == 1 ? r : 0;
    };
    ll pe = 2, fails = 0, tested = 0, worst = -N;  // worst = max of 4b - n over the tested n
    for (ll n = 3; n <= N; n++) {
        if (prime_of_pp(n)) { pe = n; continue; }
        if (n % 2 == 0) continue;
        tested++;
        ll p = prime_of_pp(pe), b = n - pe;
        if (4 * b > n) { printf("ERROR n=%lld b=%lld > n/4\n", n, b); return 1; }
        if (4 * b - n > worst) worst = 4 * b - n;
        vector<ll> qs;
        for (ll m = n; m > 1;) { ll q = spf[m]; qs.push_back(q); while (m % q == 0) m /= q; }
        bool pdivn = false;
        for (ll q : qs) {
            if (q == p) {
                pdivn = true;
                int t = 0; for (ll y = n; y % p == 0; y /= p) t++;
                bool ok = false;
                for (ll k = b + 1; k < n - b && !ok; k++) {
                    if (std::gcd(k, n) != 1) continue;
                    int v = legendre(n, k, p);
                    if (v < t + 1) { printf("ERROR n=%lld p=%lld k=%lld v=%d\n", n, p, k, v); return 1; }
                    if (v == t + 1) ok = true;
                }
                if (!ok) { fails++; printf("FAIL n=%lld prime=%lld (=p) b=%lld\n", n, p, b); fflush(stdout); }
                continue;
            }
            vector<ll> D, W;  // base q digits of n - 1 and place values
            ll w = 1;
            for (ll x = n - 1; x; x /= q) { D.push_back(x % q); W.push_back(w); if (x >= q) w *= q; }
            int L = (int)D.size();
            vector<ll> c(L, 0);
            ll j = 0;
            bool ok = false;
            while (true) {  // j runs through the dominated numbers in increasing order
                ll k = j + 1;
                if (k >= n - b) break;
                if (k > b && std::gcd(k, n) == 1) { ok = true; break; }
                int i = 0;
                while (i < L && c[i] == D[i]) { j -= c[i] * W[i]; c[i] = 0; i++; }
                if (i == L) break;
                c[i]++; j += W[i];
            }
            if (!ok) { fails++; printf("FAIL n=%lld prime=%lld p=%lld b=%lld\n", n, q, p, b); fflush(stdout); }
        }
        if (!pdivn) {
            bool ok = false;
            for (ll k = b + 1; k < n - b && !ok; k++) {
                if (std::gcd(k, n) != 1) continue;
                int v = legendre(n, k, p);
                if (v < 1) { printf("ERROR n=%lld p=%lld k=%lld v=0\n", n, p, k); return 1; }
                if (v == 1) ok = true;
            }
            if (!ok) { fails++; printf("FAIL n=%lld prime=%lld (=p, p does not divide n) b=%lld\n", n, p, b); fflush(stdout); }
        }
    }
    printf("search1: odd n <= %lld that are not prime powers: %lld tested, %lld failures, b <= n/4 at each (max of 4b - n is %lld)\n", N, tested, fails, worst);
    return 0;
}
