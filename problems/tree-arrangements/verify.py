"""Maximum linear arrangement checks. Run with Python 3.10+, assertions on."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial
from pathlib import Path
import runpy

base = Path(__file__).parent
small = runpy.run_path(str(base / "small.py"))


def automorphisms(tree):
    """All permutations preserving vertex degree, filtered by adjacency."""
    classes = defaultdict(list)
    for v, row in enumerate(tree):
        classes[len(row)].append(v)
    for parts in product(*(permutations(group) for group in classes.values())):
        image = [None]*len(tree)
        for domain, codomain in zip(classes.values(), parts):
            for i, j in zip(domain, codomain):
                image[i] = j
        if all(image[j] in tree[image[i]] for i, row in enumerate(tree) for j in row):
            yield image


def automorphism_profile(limit):
    """Sum over free trees, automorphisms and fixed choices of root."""
    profile = Counter()
    t = [0]*(limit+1)
    count = roots = reversals = 0
    for n, group in small["trees"](limit):
        for tree in group:
            color = [0]*n
            for v, row in enumerate(tree):
                for w in row:
                    if w > v:
                        color[w] = 1-color[v]
            tally = Counter()
            aut = zero = 0
            for sigma in automorphisms(tree):
                aut += 1
                fixed = [i for i, v in enumerate(sigma) if i == v]
                f = len(fixed)
                if not f:
                    assert n % 2 == 0
                    assert any(sigma[v] in tree[v] and sigma[sigma[v]] == v
                               for v in range(n))
                    zero += 1
                    continue
                for root in fixed:
                    m = sum(color[v] == color[root] for v in fixed)
                    tally[n, f, m] += 1
                    roots += 1
            count += aut
            reversals += zero
            assert aut and sum(tally.values()) == aut*len(small["codes"](tree))
            assert sum(Q(v, f) for (_, f, _), v in tally.items()) == aut-zero
            t[n] += len(small["codes"](tree))
            for key, v in tally.items():
                profile[key] += Q(v, aut)
    print("Automorphisms, fixed root choices, fixed-point-free =", count, roots, reversals)
    return profile, t


def block_profile(t, limit):
    """Compute the same rational profile from the block walk in (6)."""
    # Decorator series A(z) = sum_{h>=2} T(z^h)/h.
    A = [Q(0)]*(limit+1)
    for h in range(2, limit+1):
        for i in range(1, limit//h+1):
            A[i*h] += Q(t[i], h)
    # E[f][i] = [z^i] exp(f A(z)) by coefficient differentiation.
    E = {}
    for f in range(1, limit+1):
        E[f] = [Q(1)]
        for i in range(1, limit-f+1):
            E[f].append(f * sum(j*A[j]*E[f][i-j] for j in range(1, i+1)) / i)
    profile = Counter()
    lists = Counter({(0, 0): Q(1)})
    for m in range(1, limit+1):
        nxt = Counter()
        for (prev, children), wt in lists.items():
            for d in range(limit-prev):
                for b in range(limit-children):
                    # 0**0 equals 1, giving the only possible b=0 at d=0.
                    if d == 0 and b:
                        break
                    nxt[prev+d+1, children+b] += wt*Q(d**b, factorial(d)*factorial(b))
        lists = nxt
        for (f, children), wt in lists.items():
            if children == m-1:
                for extra, v in enumerate(E[f]):
                    if v:
                        profile[f+extra, f, m] += wt*v/m
    return profile


def model_check(limit=9):
    direct, t = automorphism_profile(limit)
    model = block_profile(t, limit)
    assert direct == model, (direct-model, model-direct)
    assert all(sum(v for (size, f, m), v in model.items() if size == n) == t[n]
               for n in range(1, limit+1))
    print(f"Joint (size, fixed count, block count) masses through n={limit} =", len(model))


def cut_checks(limit=10):
    """Check (1)-(3) for all orientations and all degree-two flip sets."""
    edges = [(0,1), (0,2), (0,3), (1,4), (4,5), (4,6)]
    for order, value in [((4,0,6,5,3,2,1),23), ((4,3,2,1,6,5,0),24)]:
        assert sum(abs(order.index(u)-order.index(v)) for u,v in edges) == value
    print("Seven-vertex example, bipartite and unrestricted values = 23 24")
    orientations = cuts = 0
    for n, group in small["trees"](limit):
        if n == 1:
            continue
        for tree in group:
            deg = list(map(len, tree))
            leaves = deg.count(1)
            levels = list(range(1, max(deg)+1))
            parent = [-1] + [min(tree[v]) for v in range(1, n)]
            assert all(parent[i] < i for i in range(1, n))
            col = [1]*n
            for i in range(1, n):
                col[i] = -col[parent[i]]
            N = [sum(d >= j for d in deg) for j in levels]
            base_score = small["score"]([d*c for d, c in zip(deg, col)])

            def difference(s, j):
                return sum((x >= j) - (x <= -j) for x in s)

            def penalty(s):
                b = [a - sum(abs(x) >= j for x in s) for a, j in zip(N, levels)]
                return sum(z*(2*(n-a)+z) for a, z in zip(N, b))

            def signs_to_degrees(signs):
                values = [0]*n
                for v, sign in enumerate(signs, 1):
                    values[v] += sign*col[v]
                    values[parent[v]] -= sign*col[v]
                return values

            cap = sum(a*(2*n-a) for a in N)
            for signs in product((1,-1), repeat=n-1):
                orientations += 1
                s = signs_to_degrees(signs)
                assert sum(s) == 0
                cost = penalty(s)
                assert 4*small["score"](s) == cap-cost-sum(difference(s,j)**2 for j in levels)
                m = sum(d-abs(x) for d, x in zip(deg, s))//2
                assert cost >= (2*leaves+2)*m
                t = [1 if x*c >= 0 else -1 for x, c in zip(s, col)]
                assert sum(t[i] != t[parent[i]] for i in range(1,n)) <= m
                ideal = [c*u*d for c, u, d in zip(col, t, deg)]
                assert sum(abs(difference(s,j)-difference(ideal,j)) for j in levels) <= 2*m
                if not m:
                    assert small["score"](s) == base_score
            eligible = [v for v in range(1, n) if deg[v] == 2]
            for chosen in product((0,1), repeat=len(eligible)):
                cuts += 1
                flipped = {v for v, bit in zip(eligible, chosen) if bit}
                t = [1]*n
                for v in range(1,n):
                    t[v] = t[parent[v]] * (-1 if v in flipped else 1)
                s = signs_to_degrees([t[parent[v]] for v in range(1,n)])
                assert all(s[v] == (0 if v in flipped else col[v]*deg[v]*t[v])
                           for v in range(n))
                r = len(flipped)
                assert penalty(s) == 2*r*leaves+2*r*r
    print(f"Identities through n={limit}, orientations and degree-two cut sets =", orientations, cuts)


def variance_checks():
    data = runpy.run_path(str(base / "covariance.py"), run_name="__main__")
    v = [8269,6448,3214,1316,486,170,58]
    g = [0,3383,3383,1913,831,316,112]
    assert all(x >= Q(y,10000) for x,y in zip(data["mu"], v))
    assert all(x >= Q(y,10000) for x,y in zip(data["g"], g))
    assert data["U2"] < Q(2327,1000) and 4*data["H"] > Q(2131,1000)
    R = (2*Q(2327,1000) - Q(3,2)*sum(x*x for x in v)/10**8
         - 2*Q(sum(x*y for x,y in zip(v,g)),10**8)
         + Q(2,3)*(1-Q(sum(g),10000))**2)
    assert R == Q(1263849151,600000000) < Q(2107,1000)
    print("Upper bound using the paper's rounded constants =", R)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    variance_checks()
    model_check()
    cut_checks()
    small["run_maxla_checks"]()
    print("All checks passed.")
