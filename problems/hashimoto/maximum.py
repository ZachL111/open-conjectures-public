"""Optimum and one compact witness for a given multiplicity.

Python 3.9+, standard library. A witness lists only the smaller moduli.
The unused residues of the optimal period are exactly the repeated classes.
"""
from argparse import ArgumentParser

# All the small nonzero optima also have type A realizations.
SMALL = {4: (2, 3), 6: (4, 3), 7: (2, 9), 8: (4, 3),
         9: (4, 9), 10: (8, 3)}


def target(m):
    """Return (x, y) for an optimal nontrivial period or None."""
    if m < 2:
        raise ValueError("The multiplicity must be at least two.")
    if m <= 10:
        return SMALL.get(m)
    u = 1 << ((m-1).bit_length()-1)
    v = 1
    while 3*v <= 2*m-1:
        v *= 3
    for factor2, factor3 in ((1, 1), (2, 1), (1, 3), (4, 1), (2, 3)):
        x, y = u//factor2, v//factor3
        threshold = x+(y+1)//2
        if x >= 4 and y >= 9 and x*y >= m+2 and (
                threshold == m or threshold <= m-2):
            return x, y
    raise AssertionError("No candidate in Theorem 2")


def maximum(m):
    """Return M(m), with 0 for the empty nontrivial class."""
    pair = target(m)
    return 0 if pair is None else pair[0]*pair[1]


def full_type_a(x, y):
    """Yield (index, residue) for every permitted type A nonsingleton."""
    n = x*y
    t, r = 1, 0
    while t < y:
        # Keep one ternary piece, continue down a second, split the third.
        yield 3*t, r
        d, a = 3*t, r+2*t
        while d < x*3*t:
            if 2*d < n:
                yield 2*d, a
            a, d = a+d, 2*d
        r, t = r+t, 3*t


def witness(m):
    """Return (n, classes), giving only the unrepeated (index, residue) pairs."""
    pair = target(m)
    if pair is None:
        return 0, []
    x, y = pair
    n = x*y
    by_size = {n//d: (d, a) for d, a in full_type_a(x, y)}
    extra = m-(n-sum(by_size))
    # Reverse the subset-interval induction. Delete a class whenever
    # the remaining target is nonnegative and different from one.
    for size in sorted(by_size, reverse=True):
        if extra >= size and extra-size != 1:
            del by_size[size]
            extra -= size
    if extra != 0 or not by_size:
        raise AssertionError("Subset construction failed")
    return n, sorted(by_size.values())


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("multiplicity", type=int)
    parser.add_argument("--witness", action="store_true",
                        help="Give the smaller moduli with one residue assignment")
    args = parser.parse_args()
    m = args.multiplicity
    if m < 2:
        parser.error("The multiplicity must be at least two.")
    n = maximum(m)
    print(f"M({m}) = {n}")
    if n == 0:
        print("No nontrivial normalized system.")
    elif args.witness:
        for d, a in witness(m)[1]:
            print(f"{a} (mod {d})")
        print(f"Use the {m} remaining residues modulo {n} as singleton classes.")


if __name__ == "__main__":
    main()
