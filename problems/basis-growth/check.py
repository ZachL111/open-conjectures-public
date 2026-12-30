#!/usr/bin/env python3
"""Exact finite examples for the rules in Sections 3, 4 and 7.

These checks are diagnostic. They cannot verify the assertions for
arbitrary bases or the existence of the absolute asymptotic thresholds.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def subsets(labels):
    for k in range(len(labels) + 1):
        yield from map(frozenset, combinations(labels, k))


def normalized(mapping):
    total = sum(mapping.values())
    return {key: Q(value, total) for key, value in mapping.items()}


def conditional_resampling():
    """Resample exactly from each (value, coloring) cell, including ties."""
    labels = tuple(range(1, 9))
    heavy = frozenset((1, 2, 3, 4))
    parents = normalized({
        (a, frozenset((a, b))): 2 + (a + 2*b) % 5
        for a, b in product(labels, repeat=2) if a != b
    })
    children = normalized({
        frozenset(s): 1 + sum(s) % 4 for s in combinations(labels, 2)
    })
    parent_incidences, child_masses = Counter(), Counter()
    for (_, B), weight in parents.items():
        for b in B:
            parent_incidences[b] += weight
    for S, weight in children.items():
        child_masses[sum(S)] += weight
    max_mass = max(child_masses.values())
    cells = defaultdict(list)
    original, resampled = Counter(), Counter()
    left_input, left_output = Counter(), Counter()
    red_options = list(subsets(sorted(heavy)))
    for (a, B), left_weight in parents.items():
        for S, right_weight in children.items():
            if B & S:
                continue
            weight = left_weight * right_weight
            original[a, S] += weight
            left_input[a, B, S] += weight
            colors = [R for R in red_options if B & heavy <= R and not S & R]
            require(len(colors) == 2 ** len(heavy - B - S), "color count")
            for R in colors:
                cells[sum(S) + a, R].append((a, B, S, weight / len(colors)))

    changed, collision_mass, total, expected_hits, sampled_hits = (Q(0),) * 5
    pair_count = 0
    for (z, red), rows in cells.items():
        mass = sum(w for _, _, _, w in rows)
        density = mass * len(red_options)
        bound = 2 ** max(len((B | S) & heavy) for _, B, S, _ in rows)
        for b in labels:
            contain = sum(w for _, B, _, w in rows if b in B)
            require(contain / mass <= bound * parent_incidences[b]
                    * max_mass / density, "conditional density bound")
            matched = sum(w for a, _, S, w in rows if b in S or a == b)
            expected_hits += contain * matched / mass
        for a, B, S, p in rows:
            for mate, second_B, replacement, q in rows:
                pair_count += 1
                weight = p*q/mass
                total += weight
                resampled[mate, replacement] += weight
                left_output[a, B, S] += weight
                require(z == mate + sum(replacement), "shifted value")
                require(mate in second_B and mate not in replacement, "new pair")
                require(not (B & replacement & heavy), "heavy collision")
                hits = (B & replacement) | (B & {mate})
                sampled_hits += weight * len(hits)
                if hits:
                    collision_mass += weight
                elif a != mate:
                    changed += weight
    require(original == resampled and left_input == left_output, "marginals")
    require(sampled_hits == expected_hits, "conditional independence")
    require(total == sum(original.values()), "preserved mass")
    require(0 < changed < total and 0 < collision_mass < total, "nontrivial cells")
    print(f"Resampling passed for {len(cells)} cells and {pair_count} ordered row pairs")


def support_peeling():
    """Exercise nonlinear costs with a changing excess, using all small multisets."""
    labels = tuple(range(1, 10))
    allowed_extras = frozenset((1, 2, 3, 5, 7, 8))
    charges = {a: 2 + a*a % 7 for a in labels}
    penalties = [
        (frozenset((1, 2, 4, 6, 8)), 3, 11),
        (frozenset((2, 3, 6, 9)), 2, 6),
        (frozenset((1, 3, 5, 7, 9)), 4, 13),
    ]
    candidates = defaultdict(list)
    for s in subsets(labels):
        candidates[sum(s)].append(s)

    def cost(ms, e):
        B = frozenset(ms)
        return sum(charges[a] for a in ms) + sum(
            q * max(0, len(B & T) + e - threshold) for T, threshold, q in penalties
        )

    best = {
        (x, e): min(ss, key=lambda S: (cost(S, e), tuple(sorted(S))))
        for x, ss in candidates.items() for e in range(8)
    }
    seen = {}
    count = longest = 0
    for length in range(8):
        for ms in combinations_with_replacement(labels, length):
            if any(a not in allowed_extras and ms.count(a) > 1 for a in ms):
                continue
            count += 1
            current = list(ms)
            steps = 0
            while True:
                B = frozenset(current)
                e = len(current) - len(B)
                value = sum(B)
                target = best[value, e]
                extras = tuple((Counter(current) - Counter(B)).elements())
                require(set(extras) <= allowed_extras, "permitted extras")
                new = list(target) + list(extras)
                new_e = len(new) - len(set(new))
                require(sum(new) == sum(ms), "preserved multiset sum")
                require(e - new_e == len(set(extras) - target), "excess drop")
                require(cost(new, new_e) <= cost(current, e), "cost monotonicity")
                if e == new_e:
                    require(set(new) == target, "canonical support")
                    key = value, e, tuple(sorted(extras))
                    require(seen.setdefault(key, sum(ms)) == sum(ms), "decoding")
                    require(cost(target, 0) <= cost(new, new_e), "terminal cost")
                    break
                current = new
                steps += 1
                require(steps <= length, "termination")
            longest = max(longest, steps)
    require(longest >= 2, "multistage peeling")
    print(f"Peeling passed for {count} multisets, with up to {longest} strict decreases")


def coins(h):
    d = h - 5
    widths = [1] + [1 << ((1 << (i - 1)) + i) for i in range(1, d+1)]
    P = widths[-1]
    radices = [v // u for u, v in zip(widths, widths[1:])]
    denoms = {P}
    for radix, width in zip(radices, widths[1:]):
        denoms.update(b*(P//width) for b in range(1, radix))
    return P, sorted(denoms)


def ordinary_sums(block, arity):
    bits = 1
    for _ in range(arity):
        nxt = 0
        for a in block:
            nxt |= bits << a
        bits = nxt
    return bits


def distinct_sums(block, limit):
    # Entry i has bit n exactly for sums n of i distinct labels processed so far.
    bits = [1] + [0] * min(limit, len(block))
    for ix, a in enumerate(block):
        for k in range(min(ix+1, len(bits)-1), 0, -1):
            bits[k] |= bits[k-1] << a
    all_sums = 0
    for b in bits:
        all_sums |= b
    return all_sums


def block_check():
    for h in range(6, 10):
        P, denoms = coins(h)
        require(2*sum(denoms) < 7*P, "weight bound")
        costs = [0]
        for target in range(1, 5*P):
            costs.append(1 + min(costs[target-c] for c in denoms if c <= target))
        require(max(costs) == costs[-1] == h-1, "mixed-radix payment cost")
        x = h
        X = x*x
        block = sorted(set(range(x, x+X)) | {x+c*X for c in denoms})
        end = 5*P*X
        sums = ordinary_sums(block, h)
        mask = (1 << end) - 1
        require((sums >> (h*x)) & mask == mask, "ordinary coverage")
        short = ordinary_sums([0] + block, h-1)
        first = (5*P-1)*X + (h-1)*x + 1
        require(not (short & mask) >> first, "gap for shorter ordinary sums")
        distinct = distinct_sums(block, P)
        limit = P*(x+X) + X*sum(denoms)
        require(limit < end and distinct.bit_length() <= limit+1, "distinct-sum gap")
        print(f"Order {h} passed, P={P}, {5*P} payments, {end} exact-order targets")


if __name__ == "__main__":
    conditional_resampling()
    support_peeling()
    block_check()
    print("All finite diagnostics passed")
