"""Finite checks for Minimum degrees and the edge deck. Python 3.10+."""
from itertools import combinations, permutations, product


def rank(rows, prime=101):
    """Forward elimination over a prime field, giving a rank lower bound over Q."""
    basis = {}
    for row in rows:
        x = [a % prime for a in row]
        for i in range(len(x)):
            value = x[i]
            if not value:
                continue
            if i in basis:
                x = [(a-value*b) % prime for a, b in zip(x, basis[i])]
            else:
                inv = pow(value, -1, prime)
                basis[i] = [a*inv % prime for a in x]
                break
    return len(basis)


def signed_paths():
    # A path and its reversal are the same graph.
    key = lambda p: min(p, p[::-1])
    paths = {key(p) for p in permutations(range(4))}
    rows = []
    for p in permutations(range(4)):
        a, b, c, d = p
        for terms in [[p, (b,c,d,a)], [p, (b,a,c,d), (a,b,d,c), (b,a,d,c)]]:
            rows.append([sum(key(t) == x for t in terms) for x in sorted(paths)])
    parity = lambda p: (-1)**sum(i > j for i, j in combinations(p, 2))
    signs = [parity(p) for p in sorted(paths)]
    assert all(sum(a*b for a, b in zip(r, signs)) == 0 for r in rows)
    assert len(paths) == 12 and rank(rows) == 11
    print("Path weights: 48 equations, rank 11 on 12 orders. Alternating vector verified.")

    # There are sixty unlabelled-edge patterns on five fixed labels and
    # one exterior alternating coefficient per possible detached vertex.
    triples = list(permutations(range(5), 3))
    rows = []
    for p in permutations(range(5)):
        a, b, c, e, z = p
        r = [0]*65
        r[triples.index((b,c,e))] = 1
        r[triples.index((b,e,c))] = 1
        rows.append(r)
        r = [0]*65
        r[triples.index((b,c,e))] = 1
        r[triples.index((c,b,a))] = 1
        r[60+z] = -parity(p)
        rows.append(r)
    assert rank(rows) == 65
    print("Five vertices: 240 equations of full column rank 65 modulo 101.")


def path_neighbors():
    # Exterior vertices in a graph with no low edge to W.
    tests = 0
    for attachment in product([0, 1], repeat=4):
        for extra in range(6):
            counts = {extra + attachment[a] + attachment[b]
                      for a, b in combinations(range(4), 2)}
            for excess in range(1, 10):
                valid = counts <= {0, excess}
                if valid:
                    assert sum(attachment) in (0, 1, 4)
                    if sum(attachment) == 1:
                        assert not extra and excess == 1
                tests += 1
    print(f"Alternating-path exterior: {tests} incidence and degree tests.")


def regular_switch():
    # K is (d+1)-regular. In one completion b leaves K, z enters K.
    # The surviving old core vertices have labels 0,...,r-1, and a=0.
    # Compare remaining degrees directly, including the restored edge zc.
    # Enough labels for arbitrary overlap between b and z neighborhoods.
    total = same = different = 0
    for d in range(1, 6):
        r = 2*d+1
        a = 0
        nb = frozenset(range(d+1))  # symmetry among labels other than a
        for nz in combinations(range(r), d):
            nz = frozenset(nz)
            for c in range(r):
                if c in nz:
                    continue
                total += 1
                if not all(int(i in nb) == int(i in nz) + int(i == c)
                           for i in range(r)):
                    continue
                if c == a:
                    assert nb - {a} == nz
                    same += 1
                else:
                    assert c in nb and a in nz and nb - {c} == nz
                    different += 1
    assert (same, different) == (5, 15)
    print(f"Regular-core replacements: {total} patterns, {same} transpositions and"
          f" {different} distinct-end configurations retain every remaining degree.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions for these checks.")
    signed_paths()
    path_neighbors()
    regular_switch()
