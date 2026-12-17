// Search 2 for odd counterexamples to Conjecture 5.2 of arXiv:2612.11603 (Chung), written
// separately from search1.cpp with a different method.
// Method: sieve of Eratosthenes, prime powers marked by repeated multiplication, n factored by trial
// division.  For each odd n <= N that is not a prime power and each prime l dividing n p, the band
// b < k < n - b is scanned upward over k coprime to n, and v_l C(n, k) is computed by Kummer's
// theorem (borrows in the base l subtraction n - k), until a k with v_l C(n, k) = v_l(n p) appears.
// The source proves n p | gcd B1(n) (Corollary 3.6) and that no prime outside n p divides
// gcd B1(n) for odd n (Lemma 3.3); so gcd B1(n) = n p exactly when every scan succeeds.
// Usage: search2 N
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <numeric>
#include <vector>
using namespace std;
typedef long long ll;

static int kummer(ll n, ll k, ll l) {  // borrows in n - k, base l
    int br = 0, cnt = 0;
    ll a = n, c = k;
    while (a || c) {
        ll d = a % l - c % l - br;
        if (d < 0) { br = 1; cnt++; } else br = 0;
        a /= l; c /= l;
    }
    return cnt;
}

int main(int argc, char **argv) {
    ll N = atoll(argv[1]);
    vector<uint8_t> comp(N + 1, 0), ppow(N + 1, 0);
    vector<ll> primes;
    for (ll i = 2; i <= N; i++) {
        if (comp[i]) continue;
        primes.push_back(i);
        for (ll j = i * i; j <= N; j += i) comp[j] = 1;
        for (ll m = i; m <= N; m *= i) { ppow[m] = 1; if (m > N / i) break; }
    }
    ll pe = 2, fails = 0, tested = 0, scans = 0;  // scans = number of (n, prime) band scans
    for (ll n = 3; n <= N; n++) {
        if (ppow[n]) { pe = n; continue; }
        if (!(n & 1)) continue;
        tested++;
        ll p = pe;  // the prime of pe: its least prime factor
        for (ll r : primes) { if (r * r > pe) break; if (pe % r == 0) { p = r; break; } }
        ll b = n - pe;
        vector<ll> ls;  // primes dividing n p
        ll m = n;
        for (ll r : primes) {
            if (r * r > m) break;
            if (m % r == 0) { ls.push_back(r); while (m % r == 0) m /= r; }
        }
        if (m > 1) ls.push_back(m);
        bool pin = false;
        for (ll r : ls) if (r == p) pin = true;
        if (!pin) ls.push_back(p);
        for (ll l : ls) {
            scans++;
            int target = 0;
            for (ll y = n; y % l == 0; y /= l) target++;
            if (l == p) target++;
            bool ok = false;
            for (ll k = b + 1; k < n - b; k++) {
                if (std::gcd(k, n) != 1) continue;
                int v = kummer(n, k, l);
                if (v < target) { printf("ERROR n=%lld l=%lld k=%lld\n", n, l, k); return 1; }
                if (v == target) { ok = true; break; }
            }
            if (!ok) { fails++; printf("FAIL n=%lld prime=%lld p=%lld b=%lld\n", n, l, p, b); fflush(stdout); }
        }
    }
    printf("search2: odd n <= %lld that are not prime powers: %lld tested, %lld prime scans, %lld failures\n", N, tested, scans, fails);
    return 0;
}
