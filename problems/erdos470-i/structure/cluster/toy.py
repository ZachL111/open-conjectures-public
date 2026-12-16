"""Finite regression examples for the lower-end argument at smaller bases."""
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent.parent/'nine'))
from search import interval_primes,divisors,subset_bits


def test(m):
    base=divisors(m)
    assert sum(base)==2*m-6 and m%12==3
    cutoff=48*m
    candidates=sum(1<<x for x in range(6,cutoff,12))
    primes=list(interval_primes(m-4,2*m-41))
    checks=gaps=0
    for i,p in enumerate(primes):
        if p>4*m//3-47:break
        for j in range(i+1,len(primes)):
            q=primes[j]
            if q<m+26 or 2*q>3*m-160:continue
            start=subset_bits([v*d for v in (1,p,q) for d in base],cutoff)
            for r in primes[j+1:]:
                checks+=1
                bits=start
                for d in base:
                    if d*r>=cutoff:break
                    bits |= bits<<(d*r)
                holes=candidates&~bits
                while holes:
                    low=holes&-holes
                    E=low.bit_length()-1
                    x=E-m
                    assert {p,q,r}<={x-2,x+2,x+4,x+8}
                    gaps+=1
                    holes^=low
    print(m,checks,gaps)


if __name__=='__main__':
    test(315)
    test(1155)
