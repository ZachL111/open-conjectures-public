"""Exact checks of candidate counts and two independent checks of the signed root."""
# The sorted count method for the simple majority threshold also appears in
# OpenWitness post 9911. Here we retain all counts to test every quota.
from collections import defaultdict
from decimal import Decimal as Dec, localcontext
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
from math import factorial


def quota_probabilities(m, max_n):
    """Count rank profiles by the sorted vector of approvals of a fixed candidate."""
    d = m - 1
    ballot = [(bits, factorial(sum(bits)) * factorial(d - sum(bits)))
              for bits in product((0, 1), repeat=d)]
    assert sum(weight for _, weight in ballot) == factorial(m)
    profiles = {(0,) * d: 1}
    answers = {}
    for n in range(1, max_n + 1):
        updated = defaultdict(int)
        for counts, total in profiles.items():
            # All representatives of a permutation orbit have the same transition
            # counts to every other orbit, by relabeling rivals on this ballot.
            for bits, weight in ballot:
                key = tuple(sorted(x + y for x, y in zip(counts, bits)))
                updated[key] += total * weight
        profiles = updated
        denom = factorial(m) ** n
        assert sum(profiles.values()) == denom
        for q in range(n // 2 + 1, n + 1):
            wins = m * sum(v for k, v in profiles.items() if k[0] >= q)
            assert 0 < wins <= denom
            answers[n, q] = F(wins, denom)
        assert answers[n, n] == F(1, m ** (n - 1))
    return answers


def brute_force(m, n):
    """Enumerate full profiles after fixing the first ballot by neutrality."""
    ballots = list(permutations(range(m)))  # rank by candidate, smaller is better
    counts = [0] * (n + 1)
    for others in product(ballots, repeat=n - 1):
        votes = (ballots[0],) + others
        best = max(min(sum(b[i] < b[j] for b in votes)
                       for j in range(m) if j != i) for i in range(m))
        counts[best] += 1
    return {q: F(sum(counts[q:]), len(ballots) ** (n - 1))
            for q in range(n // 2 + 1, n + 1)}


def elections():
    checked = exhaustive = profiles = 0
    last = None
    for m in range(2, 8):
        answers = quota_probabilities(m, 9)
        for n in range(2, 10):
            if factorial(m) ** (n - 1) <= 20000:
                profiles += factorial(m) ** (n - 1)
                for q, prob in brute_force(m, n).items():
                    assert answers[n, q] == prob
                    exhaustive += 1
        for (n, q), prob in sorted(answers.items()):
            if n >= 2 and last:
                assert last[n, q] > prob
                checked += 1
        print(f"m={m}, strict n=4: {answers[4, 3]}, n=6: {answers[6, 4]}")
        last = answers
    print(f"{checked} exact adjacent comparisons, m=2..6, n=2..9, all strict quotas")
    print(f"{exhaustive} direct checks, {profiles} profiles with first ballot fixed")


def coefficients(probs):
    values = [F(1)]
    for p in probs:
        values = [a * (1-p) + b*p for a,b in zip(values + [0], [0] + values)]
    assert sum(values) == 1
    return values


def derivatives(ps, masses, h):
    """Check the lemma and derivatives by two exact rational calculations."""
    n = len(ps)
    avg = sum(ps)
    tau, W = masses[h], sum(masses[h+1:])
    # Differentiate the exponential tilt on the whole support.
    A = avg - h
    V = sum((k - avg)**2 * v for k, v in enumerate(masses))
    T = sum((k - avg)**3 * v for k, v in enumerate(masses))
    W1 = sum((k - avg) * masses[k] for k in range(h + 1, n + 1))
    # Separately compute the conditional law of a success given S=h.
    pi = [p * coefficients(ps[:i] + ps[i+1:])[h-1] / tau for i,p in enumerate(ps)]
    assert sum(pi) == h
    b = [(1-r)*p for r,p in zip(pi, ps)]
    c = [r*(1-p) for r,p in zip(pi, ps)]
    B,C = sum(b),sum(c)
    B1 = sum(w*(1-p) for w,p in zip(b, ps))
    B2 = sum(w*(1-p)*(1-2*p) for w,p in zip(b, ps))
    D, D1 = V*B-A*B1, T*B-A*B2
    assert 0 < W < 1 and W1 == tau*B and A == B-C
    assert D > 0 and B1*D > B*D1
    u = sum(w*p for w,p in zip(b, ps))/B
    v = sum(w*p for w,p in zip(c, ps))/C
    gap = sum((z/C-y/B)*p*p for y,z,p in zip(b,c,ps))
    assert gap >= 0 and D1/D == 1-2*(u+gap)/(1-u+v)


def dec(v):
    return Dec(v.numerator) / Dec(v.denominator)


def root_check(masses, h):
    """Numerical check with 64 decimal digits. This part is not interval arithmetic."""
    n = len(masses)-1
    above = sum((k-h)*v for k,v in enumerate(masses)) > 0
    # Reflect when necessary so the target is always in the lower tail.
    if not above:
        masses, h = masses[::-1], n-h
    mean = sum(k*v for k,v in enumerate(masses))
    if mean == h:
        tail = Dec("0.5")
    else:
        a = list(map(dec, masses))
        if h == 0:
            rate = -a[0].ln()
        else:
            # Find y=exp(tilt) from the tilted mean using only the mass function.
            lo, hi = Dec(0), Dec(1)
            for _ in range(180):
                y = (lo+hi)/2
                f = Dec(0)
                for j in range(n,-1,-1):
                    f = f*y+(j-h)*a[j]
                if f < 0:
                    lo = y
                else:
                    hi = y
            den = Dec(0)
            for v in reversed(a):
                den = den*y+v
            rate = h*y.ln()-den.ln()
        assert 0 < rate < 32
        # Phi(-sqrt(2I)) = 1/2 - sqrt(I/pi) sum (-I)^j / (j! (2j+1)).
        pi = Dec("3.141592653589793238462643383279502884197169399375105820974944592")
        term = total = Dec(1)
        for j in range(1, 220):
            term *= -rate/j
            total += term/(2*j+1)
            if abs(term) < Dec("1e-56"):
                break
        assert abs(term) < Dec("1e-56")
        tail = Dec("0.5") - (rate/pi).sqrt()*total
    assert dec(sum(masses[:h])) + Dec("1e-35") < tail < dec(sum(masses[:h+1])) - Dec("1e-35")


def bernoulli():
    exact = numeric = cases = 0
    grid = (F(1,16), F(1,3), F(1,2), F(4,5), F(15,16))
    with localcontext() as ctx:
        ctx.prec = 64
        for n in range(1,7):
            for ps in combinations_with_replacement(grid,n):
                cases += 1
                masses = coefficients(ps)
                for h in range(n+1):
                    if 0 < h < n:
                        derivatives(ps, masses, h)
                        exact += 1
                    root_check(masses, h)
                    numeric += 1
    print(f"{cases} probability vectors, {exact} exact derivative checks")
    print(f"{numeric} signed-root comparisons at 64 decimal digits, including endpoints")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable checks.")
    elections()
    bernoulli()
