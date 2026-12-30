"""Finite verification for the normalized disjoint covering theorem.

Python 3.9+, standard library. The proof of the uniform bound and the
exact maximum formula is mathematical. The search below independently
enumerates modulus lists through 32 repeats *within* the proved bound.
It does not attempt to classify residue assignments up to isomorphism.
"""
import argparse
from collections import Counter
from hashlib import sha256
from json import loads
from math import gcd
from pathlib import Path

import maximum as formula

# Ekhad, Fraenkel and Zeilberger's Maple output:
# https://sites.math.rutgers.edu/~zeilberg/tokhniot/oBFF1.txt
# One decimal record per line "m,n,d_1,...,d_k", sorted numerically as
# tuples with no spaces, LF line endings, including a final LF.
MAPLE_DIGEST = "efb97e5f0bf226a6b8c72339eed68c7e78619a26d3d887a61c3ce22f1627b9b7"


def require(condition, *details):
    if not condition:
        raise AssertionError(details)


def parse_maple(path):
    text = Path(path).read_text(encoding="ascii")
    block = text[text.index("[{"):text.rindex("}]")+2]
    rows = loads("".join(block.split()).replace("{", "[").replace("}", "]"))
    require(len(rows) == 32, len(rows))
    out = []
    for m, group in enumerate(rows, 1):
        for record in group:
            *ds, (n, repeats) = record
            require(m == repeats and ds == sorted(set(ds)), record)
            out.append((m, n, *ds))
    return sorted(out)


def digest(records):
    text = "".join(",".join(map(str, v))+"\n" for v in sorted(records))
    return sha256(text.encode("ascii")).hexdigest()


def choices(n, limit):
    """Enumerate lists of smaller indices with necessary volume and gcd tests."""
    def descend(m, selected, remaining):
        if m < 2:
            return
        if m <= limit and selected:
            yield (m, n, *selected)
        if m - limit > sum(n//d for d in remaining):
            return
        for i, d in enumerate(remaining):
            compatible = tuple(k for k in remaining[i+1:] if gcd(d, k) > 1)
            yield from descend(m-n//d, selected+(d,), compatible)
    divisors = tuple(d for d in range(3, n) if n % d == 0)
    yield from descend(n, (), divisors)


def witness(indices):
    """Disjoint residue assignments, by exhaustive backtracking."""
    def solve(domains):
        if not domains:
            return ()
        d, residues = min(domains, key=lambda x: len(x[1]))
        # A common translation makes the first residue zero.
        if len(domains) == len(indices):
            residues = (0,)
        for a in residues:
            nxt = []
            for e, candidates in domains:
                if e == d:
                    continue
                g = gcd(d, e)
                live = tuple(b for b in candidates if (a-b) % g)
                if not live:
                    break
                nxt.append((e, live))
            else:
                t = solve(nxt)
                if t is not None:
                    return ((d, a),) + t
        return None
    return solve([(d, tuple(range(d))) for d in indices])


def check_residues(n, m, indices, assignment):
    """Independent direct verification over all n residues."""
    require(sorted(d for d, a in assignment) == list(indices))
    seen = bytearray(n)
    for d, a in assignment:
        require(3 <= d < n and n % d == 0 and 0 <= a < d)
        for z in range(a, n, d):
            require(not seen[z])
            seen[z] = 1
    require(seen.count(0) == m, n, m, assignment)


def enumerate_records(limit):
    tested = 0
    records = []
    for n in range(3, (2*limit-1)**2//8 + 1):
        for m, _, *ds in choices(n, limit):
            tested += 1
            w = witness(ds)
            if w is not None:
                check_residues(n, m, ds, w)
                records.append((m, n, *ds))
    require(len(records) == len(set(records)))
    return tested, sorted(records)


def powers(p, limit):
    x = 1
    while x <= limit:
        yield x
        x *= p


def smooth_maxima(limit):
    """Evaluate the two size sets independently of the five tests."""
    max_period = (2*limit-1)**2//8
    answer = [0]*(limit+1)
    mask = (1 << (limit+1))-1
    for x in powers(2, max_period):
        for y in powers(3, max_period//x):
            n = x*y
            if n < 3:
                continue
            indices = [i*j for i in powers(2, x) for j in powers(3, y)
                       if 3 <= i*j < n]
            for prime in (2, 3):
                sizes = [n//d for d in indices if d % prime == 0]
                least = n-sum(sizes)
                if least > limit:
                    continue
                bits = 1 << least
                for z in sizes:
                    if z <= limit:
                        bits |= (bits << z) & mask
                # Deleting every nonsingleton gives m=n and is excluded.
                for m in range(max(2, least), min(limit, n-1)+1):
                    if (bits >> m) & 1:
                        answer[m] = max(answer[m], n)
    return answer


def check_formula(limit):
    best = smooth_maxima(limit)
    for m in range(2, limit+1):
        n = formula.maximum(m)
        period, classes = formula.witness(m)
        require(period == n == best[m], m, period, n, best[m])
        if n == 0:
            require(m in (2, 3, 5) and not classes)
            continue
        require(8*n <= (2*m-1)**2 and n % 6 == 0)
        require(classes and sum(n//d for d, a in classes) == n-m)
        for i, (d, a) in enumerate(classes):
            require(3 <= d < n and n % d == 0 and 0 <= a < d)
            for j in range(i):
                e, b = classes[j]
                require(e < d and (a-b) % gcd(d, e) != 0)
        if m <= 128:
            check_residues(n, m, [d for d, a in classes], classes)
        if m >= 30:
            require(121*n >= 6*(2*m-5)**2)
    print(f"Five tests, subset maxima and residue witnesses agree through m={limit}.")
    return best


def arithmetic():
    targets = [(4, 9), (8, 9), (4, 27), (8, 27),
               (16, 27), (32, 27), (16, 81)]
    covered = set()
    for x, y in targets:
        threshold = x+(y+1)//2
        low = ((8*(threshold+1))**2+360)//361
        high = x*y-2
        covered.update(range(low, high+1))
        print("A interval", x, y, threshold, low, high)
    require(set(range(18, 900)) <= covered)
    # At n=900, (19/8)*30-3/2 >= (4/sqrt(3))*sqrt(902).
    require(3*(19*30-12)**2 >= 16*902*64)
    require((6*53*8)**2*11 > (5*88*19)**2)
    require(10*4*64 > 361*7)
    for a in range(1, 9):
        for b in range(1, 7):
            x, y = 2**a, 3**b
            for p in (2, 3):
                if (p == 2 and a < 3) or (p == 3 and min(a, b) < 2):
                    continue
                n = x*y
                sizes = sorted(i*j for i in powers(2, x) for j in powers(3, y)
                               if 1 < i*j and n//(i*j) >= 3 and n//(i*j) % p == 0)
                S = sum(sizes)
                T = (x+3*y+1)//2 if p == 2 else x+(y+1)//2
                require(n-S == T)
                bits = 1
                for size in sizes:
                    bits |= bits << size
                require(bits == ((1 << (S+1))-1) ^ 2 ^ (1 << (S-1)), x, y, p)
    print("Exact arithmetic and sample subset intervals agree.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--maple", help="Optional local copy of oBFF1.txt for full record comparison")
    parser.add_argument("--list", action="store_true", help="Print every computed list")
    args = parser.parse_args()
    arithmetic()
    tested, records = enumerate_records(32)
    print("Candidate lists after volume and gcd filters", tested)
    print("Realizable nontrivial lists", len(records))
    print("Normalized SHA-256", digest(records))
    require(digest(records) == MAPLE_DIGEST)
    if args.maple:
        require(parse_maple(args.maple) == records)
        print("All records match the supplied Maple output.")
    counts = Counter(row[0] for row in records)
    maximum = check_formula(4096)
    print("m  lists  largest modulus (0 means absent)")
    for m in range(2, 33):
        actual = max((row[1] for row in records if row[0] == m), default=0)
        require(actual == maximum[m], m, actual, maximum[m])
        print(f"{m:2} {counts[m]:5} {actual:8}")
    if args.list:
        for record in records:
            print(",".join(map(str, record)))


if __name__ == "__main__":
    main()
