"""Check nonsingularity and counts for small primes by exact rational arithmetic."""
from fractions import Fraction
from math import comb, isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2,isqrt(n)+1))


def bernoulli(n):
    b = [Fraction(1), Fraction(-1, 2)]
    for j in range(2,n+1,2):
        b.append(-(1+(j+1)*b[1]+sum(comb(j+1,i)*b[i] for i in range(2,j,2)))/(j+1))
        b.append(Fraction(0))
    return b


def residue(b, q):
    return b.numerator * pow(b.denominator,-1,q) % q


def main():
    limit = 500
    B = bernoulli(2*limit)
    pairs = 0
    maxima = {}
    for p in range(5,limit+1):
        if not prime(p):
            continue
        I = [r for r in range(2,p-1,2) if B[r].numerator % p == 0]
        for r in I:
            assert r >= 12
            a = B[r]/r
            b = B[r+p-1]/(r+p-1)
            d = residue((b-a)/p,p)
            assert d != 0
            pairs += 1
            if p == 37:
                print(f"p={p}, r={r}, slope={d}")
        if I:
            maxima.setdefault(len(I),[]).append(p)
    print(f"Checked {pairs} nonsingular irregular pairs at primes up to {limit}")
    for index, primes in sorted(maxima.items()):
        print(f"index {index}: {len(primes)} primes, {primes}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to keep proof checks enabled.")
    main()
