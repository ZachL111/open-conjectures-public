"""Second implementation, written from the model description without reading check.py.

Configurations are labelled (one option per vertex) on an explicit graph, the jump chain is
solved by sparse elimination over the rationals, and the urn law is enumerated draw by
draw. Nothing is imported from this repository.
"""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run these checks with Python assertions enabled")

def error_probability(adj, start, rates, wrong=None):
    """Probability that consensus is on an option other than 0, or on an option in the set wrong if
    it is given. A vertex holding option a updates at rate rates[a] and copies a uniform neighbour."""
    n = len(adj)
    index, order, todo = {start: 0}, [start], [start]
    rows = []
    while todo:
        s = todo.pop(0)
        row, total = {}, F(0)
        for v in range(n):
            for u in adj[v]:
                if s[u] != s[v]:
                    w = F(rates[s[v]]) / len(adj[v])
                    t = s[:v] + (s[u],) + s[v + 1:]
                    row[t] = row.get(t, F(0)) + w
                    total += w
        eq, const = {s: F(1)}, F(0)
        for t, w in row.items():
            if len(set(t)) == 1:
                const += (w / total) * (t[0] != 0 if wrong is None else t[0] in wrong)
            else:
                if t not in index:
                    index[t] = len(order); order.append(t); todo.append(t)
                eq[t] = eq.get(t, F(0)) - w / total
        rows.append((eq, const))
    # Sparse elimination, last state first. eq maps a state to its coefficient.
    for c in range(len(order) - 1, 0, -1):
        t = order[c]
        eq, const = rows[c]
        piv = eq.pop(t)
        for r in range(c):
            other, oc = rows[r]
            if t in other:
                f = other.pop(t) / piv
                for u, w in eq.items():
                    x = other.get(u, F(0)) - f * w
                    if x:
                        other[u] = x
                    else:
                        other.pop(u, None)
                rows[r] = (other, oc - f * const)
    eq, const = rows[0]
    assert set(eq) == {start}
    return const / eq[start]


def complete_graph(n):
    return [[u for u in range(n) if u != v] for v in range(n)]


def cycle(n):
    return [[(v - 1) % n, (v + 1) % n] for v in range(n)]


def two_option(r, n, x):
    return F(r ** (n - x) - 1, r ** n - 1)


def urn_average(i, j, n, f):
    if i + j == n:
        return f(i)
    return (F(i, i + j) * urn_average(i + 1, j, n, f) + F(j, i + j) * urn_average(i, j + 1, n, f))


def above_conjecture(value, r, n, i, j):
    """value > (r^(N j/(i+j)) - 1)/(r^N - 1), decided by integer powers."""
    y = value * (r ** n - 1) + 1
    return y > 0 and y ** (i + j) > F(r) ** (n * j)


def main():
    e = error_probability(complete_graph(3), (0, 1, 2), (1, 4, 5))
    print("triangle, rates 1 4 5:", e, "; conjectured bound", F(4 ** 3 // 8 - 1, 4 ** 3 - 1),
          "; exceeds:", above_conjecture(e, 4, 3, 1, 1))
    assert e == F(47, 217)
    tested, margin = 0, []
    for n in (3, 4, 5):
        for rates in ((1, 2, 3), (1, 2, 50), (1, 4, 5), (1, F(3, 2), 2)):
            r = rates[1]
            for i in range(1, n - 1):
                for j in range(1, n - i):
                    k = n - i - j
                    start = (0,) * i + (1,) * j + (2,) * k
                    e = error_probability(complete_graph(n), start, rates)
                    low = urn_average(i, j, n, lambda x: (F(r) ** (n - x) - 1) / (F(r) ** n - 1))
                    high = (F(r) ** (n - i) - 1) / (F(r) ** n - 1)
                    gap = F(r) * (n - 1) / F(rates[2]) * sum(F(1, s) for s in range(1, k + 1))
                    assert low < e < high and e - low <= gap
                    margin.append((e - low) / gap)
                    assert above_conjecture(low, F(r), n, i, j)
                    tested += 1
    for rates in ((1, 2, 3, 4), (1, 3, 4, 9)):
        for start in ((0, 1, 2, 3), (0, 1, 1, 2)):
            n, i, j = len(start), start.count(0), start.count(1)
            r = rates[1]
            e = error_probability(complete_graph(n), start, rates)
            low = urn_average(i, j, n, lambda x: two_option(r, n, x))
            assert low < e < two_option(r, n, i) and above_conjecture(low, r, n, i, j)
            tested += 1
    assert tested == 44 and len(margin) == 40
    print("complete graphs, strict interval and comparison with the conjecture:", tested, "configurations")
    print("  (error - L)/gap over the", len(margin), "three-rate cases ranges from", min(margin), "to", max(margin))
    e5 = error_probability(cycle(5), (0, 1, 1, 0, 2), (1, 4, 1024))
    print("five-cycle 1 2 2 1 3, rates 1 4 1024:", e5)
    assert F(15, 1023) <= e5 < F(31, 1023) and not above_conjecture(e5, 4, 5, 2, 2)
    for order in ((0, 1, 2, 1, 0), (0, 1, 0, 1, 2), (0, 0, 1, 1, 2)):
        x = error_probability(cycle(5), order, (1, 4, 1024))
        assert above_conjecture(x, 4, 5, 2, 2)
        print("five-cycle", *(o + 1 for o in order), "same rates:", x, "about", (x.numerator * 10 ** 6) // x.denominator, "millionths; exceeds:", above_conjecture(x, 4, 5, 2, 2))
    k5 = error_probability(complete_graph(5), (0, 1, 1, 0, 2), (1, 4, 1024))
    print("complete graph, same counts and rates:", k5)
    assert above_conjecture(k5, 4, 5, 2, 2)

    cases = [(complete_graph(4), (0, 1, 2, 2), (1, 3, F(5, 2))), (complete_graph(3), (0, 1, 2), (1, 4, 5)),
             (cycle(5), (0, 1, 1, 0, 2), (1, 4, 7)), (cycle(5), (0, 1, 2, 1, 0), (1, 4, 7)),
             (cycle(4), (0, 1, 2, 3), (1, 2, 3, F(7, 2)))]
    for adj, start, rates in cases:
        prob = [error_probability(adj, start, rates, {c}) for c in range(len(rates))]
        product = F(1)
        for c in start:
            product *= F(rates[c])
        assert sum(prob) == 1
        assert sum(F(rates[c]) ** len(start) * prob[c] for c in range(len(rates))) == product
    print("linear identity for the consensus probabilities:", len(cases), "graphs")


if __name__ == "__main__":
    main()
