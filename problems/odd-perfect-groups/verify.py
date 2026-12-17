"""Check the smooth-value tail and add it to the finite upper bounds."""
from math import isqrt
from pathlib import Path
from fractions import Fraction
import sys

K = 100_000
X = 1 << 30
SCALE = 10 ** 13
DEN = 1 << 128
TARGETS = {7: 10, 11: 23, 13: 31, 17: 36, 19: 39, 23: 41}


def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p) + 1))


def tail(start, count):
    # First count eligible primes. C[j] counts squarefree products whose
    # sum of lower bounds on 32 log_2(prime) is j.
    bases = [p for p in range(start, 2000) if p % 3 == 1 and prime(p)][:count]
    assert len(bases) == count
    C = [1]
    for p in bases:
        shift = (p ** 32).bit_length() - 1
        C = [a + b for a, b in zip(C + [0]*shift, [0]*shift + C)]
    assert sum(C) == 1 << count
    num = 0
    for j, multiplicity in enumerate(C):
        # Upper bound for 2^128 times 2^(-j/64), computed by six square roots.
        y = 1 << max(0, 128 * 64 - j)
        for _ in range(6):
            y = isqrt(y)
        num += multiplicity * min(DEN // X, y + 1)
    return Fraction(num * 7 * (X+1), DEN * 6 * (X-1))


def ceil_units(v):
    return -(-v.numerator // v.denominator)


def check(lines):
    # The C++ output must be generated afresh. Its table is a transcript.
    for start, count in TARGETS.items():
        assert next(lines).split() == ['minimum', str(start)]
        score = 0
        for i in range(1, 46):
            rank, key, upper, cumulative = map(int, next(lines).split())
            assert rank == i and prime(key) and start <= key <= K
            if rank <= count:
                assert 250*upper >= SCALE  # larger than the unlisted group bound
                score += upper
                assert score == cumulative
        T = ceil_units(SCALE * tail(start, count))
        assert (score+T)*1000 < 693*SCALE
        print(start, count, score, T, score + T)
    assert not list(lines)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python3 verify.py fresh-sieve-output.txt')
    print('least-prime-bound high-even-count finite tail total (scale 10^13)')
    check(iter(Path(sys.argv[1]).read_text().splitlines()))
