"""Exact examples of the slot, rearrangement, orbit and assignment arguments."""
from itertools import combinations, product
from math import lcm, prod
from random import Random

class Circle:
    def __init__(self, n, s):
        self.letters = set(range(n))
        self.k = n - s
        self.start = list(range(self.k + 1))
        self.slots = self.start.copy()
        self.centres = self.letters.difference(self.start)
        self.output = []

    def visit(self, j, centre=None):
        self.output.append(self.slots[j])
        if centre is not None:
            self.centres.remove(centre)
            self.centres.add(self.slots[j])
            self.slots[j] = centre

    def sweep(self, changes):
        for j in range(len(self.slots)):
            self.visit(j, changes.get(j))

    def arrange(self, target):
        # One sweep to match the new centre set.
        wanted = self.letters.difference(target)
        moving = [i for i, x in enumerate(self.slots) if x in wanted]
        surplus = sorted(self.centres - wanted)
        assert len(moving) == len(surplus)
        self.sweep(dict(zip(moving, surplus)))
        assert self.centres == wanted

        # Decompose the slot permutation as two reflections on each cycle.
        p = [target.index(x) for x in self.slots]
        remaining = set(range(len(p)))
        swaps = [[], []]
        while remaining:
            i = min(remaining)
            cycle = []
            while i in remaining:
                remaining.remove(i)
                cycle.append(i)
                i = p[i]
            assert i == cycle[0]
            for r in (0, 1):
                for h, a in enumerate(cycle):
                    b = cycle[(r - h) % len(cycle)]
                    if a < b:
                        swaps[r].append((a, b))
        for layer in swaps:
            r = len(self.centres)
            for j in range(0, len(layer), r):
                batch = layer[j:j+r]
                tokens = list(sorted(self.centres))[:len(batch)]
                for side in (0, 1, 0):
                    changes = {pair[side]: x for pair, x in zip(batch, tokens)}
                    tokens = [self.slots[i] for i in changes]
                    self.sweep(changes)
                assert self.centres == wanted
        assert self.slots == target

    def family(self, F, lists, requests, Q, chi):
        q = [len(a) for a in lists]
        P, L = prod(q), lcm(*q)
        assert all(z % Q == 0 for z in q)
        fixed = self.letters.difference(F, *lists)
        assert set(requests) <= fixed
        layout = []
        for g in range(Q):
            layout += [(None, x) for x in sorted(requests) if requests[x] == g]
            if g + 1 < Q:
                layout.append((0, g + 1))
        for i, size in enumerate(q):
            layout += [(i, h) for h in range(Q if i == 0 else 1, size)]
        layout += [(None, x) for x in sorted(fixed - set(requests))]
        assert len(layout) == self.k + 1
        domain = list(product(*(range(z) for z in q)))
        kernel = {w for w in domain if chi(w) == 0}
        required = {(x, w) for w in domain for x, g in requests.items() if g == chi(w)}
        walks = 0
        while kernel:
            z = min(kernel)
            target = [(x if i is None else lists[i][(x + z[i]) % q[i]])
                      for i, x in layout]
            self.arrange(target)
            w = list(z)
            for u in range(L):
                kernel.remove(tuple(w))
                for j, (i, x) in enumerate(layout):
                    if i is None:
                        if x in requests:
                            g = requests[x]
                            assert w == [(v - u + g * (h == 0)) % q[h]
                                         for h, v in enumerate(z)]
                            assert self.centres == set(F).union(a[v] for a, v in zip(lists, w))
                            required.remove((x, tuple(w)))
                        self.visit(j)
                    else:
                        self.visit(j, lists[i][w[i]])
                        w[i] = (w[i] + 1) % q[i]
            assert self.slots == target and tuple(w) == z
            walks += 1
        assert walks * Q * L == P and not required

    def check_word(self, targets):
        self.arrange(self.start)
        w = self.output + self.output[:self.k]
        found = set()
        for i in range(len(self.output)):
            window = set(w[i:i+self.k])
            assert len(window) == self.k
            found.add(frozenset(self.letters - window))
        assert targets <= found
        print(len(self.letters), self.k, len(self.output), 'letters,', len(targets), 'requests covered')


def test_layer():
    # Three reserve blocks of size 4 with one missing letter each.
    # There are four more missing letters among the six outside.
    c = Circle(18, 7)
    lists = [range(4*i, 4*i+4) for i in range(3)]
    outside = range(12, 18)
    parents = {}
    targets = set()
    for X in combinations(outside, 4):
        for g, x in enumerate(X[:2]):
            F = frozenset(X) - {x}
            parents.setdefault(F, {})[x] = g
        targets.update(frozenset((*X, *z)) for z in product(*lists))
    for F, requests in parents.items():
        c.family(F, lists, requests, 2, lambda w: (w[0] - w[1]) % 2)
    c.check_word(targets)


def test_unequal_lists():
    for sizes, Q in [([9, 6], 3), ([8, 6, 4, 2], 2)]:
        lists = []
        for i, q in enumerate(sizes):
            lists.append([sum(sizes[:i]) + (-j if i % 2 else j) % q for j in range(q)])
        n = sum(sizes) + 5
        c = Circle(n, len(sizes)+2)
        F = {n - 1}
        requests = {x: x % Q for x in range(n - 5, n - 1)}
        c.family(F, lists, requests, Q, lambda w: (sum(w[::2]) - sum(w[1::2])) % Q)
        targets = {frozenset((*F, *z, x)) for z in product(*lists) for x, g in requests.items()
                   if sum(z) % Q == g}
        c.check_word(targets)


def test_rearrangements():
    random = Random(20261230)
    for n in range(4, 22):
        for s in range(2, n):
            c = Circle(n, s)
            for _ in range(12):
                c.arrange(random.sample(range(n), n - s + 1))
            c.arrange(c.start)
            w = c.output + c.output[:c.k]
            assert all(len(set(w[i:i+c.k])) == c.k for i in range(len(c.output)))
    print('Slot rearrangement and wraparound tests passed')


if __name__ == '__main__':
    test_layer()
    test_unequal_lists()
    test_rearrangements()
