"""Build the stronger deficit tables and apply seven-base certificates."""
from collections import Counter
from pathlib import Path
from math import prod
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import six

original_bases=six.bases
original_certificate=six.certificate
original_restrict=six.restrict
def bases(lo,hi):
    return [q for q in original_bases(lo,hi) if q <= 5_000_000 or pow(2,q-1,q)==1]

def lower(k,m):
    if k>=5 and m%5 and m%7:
        return 1001
    if k==3:
        return 6 if 315%m==0 else 18 if 105%m==0 else 42
    if k==4:
        return 6 if 1155%m==0 else 18 if 33705%m==0 else 30
    if k==5:
        return 30 if 449295%m==0 else 70
    assert k==6
    return 6 if 815634435%m==0 else 10

def aux():
    six.bases=bases
    assert six.verify(3,41)=={(105,18),(315,6)}
    assert six.verify(4,29)=={(1155,6),(33705,18)}
    assert six.verify(5,69)=={(449295,30)}
    six.bases=lambda a,b:[p for p in bases(a,b) if p not in (5,7)]
    assert not six.verify(5,1000)
    assert not six.verify(6,1000)
    six.bases=bases

def certificate(P,m,s,r):
    # Optional shortcut from the companion paper under ../../structure.
    if any(m%a==0 for a in (315,1155,1365)):
        return 0
    mask=original_certificate(P,m,s,r)
    if mask is not None or r!=1:
        return mask
    h=g=1
    for p,z,f in P:
        h*=p if f else (p*z-1)//(p-1)
        g*=p-1 if f else z
    if 2*g<=h:
        return None
    # Last base is at most qmax. Check the transfer directly.
    qmax=(2*g-1)//(2*g-h)
    mask=original_certificate(P,m,s,0)
    if mask is not None:
        B,G,_=six.interval(six.divisors(P))
        if qmax*G<=s-m-2*B+1:
            return mask
    return None

def initialize():
    six.bases=bases
    six.dmin=lower
    six.certificate=certificate

def inventory():
    histogram=Counter()
    def restrict(P,fixed,m,holes):
        residual=original_restrict(P,fixed,m,holes)
        for e in range(1,residual.bit_length()):
            if (residual>>e)&1:
                histogram[e]+=1
        return 0
    six.restrict=restrict
    six.verify(7)
    six.restrict=original_restrict
    print('initial excesses', sorted(histogram.items()),flush=True)

if __name__=='__main__':
    aux()
    initialize()
    inventory()
