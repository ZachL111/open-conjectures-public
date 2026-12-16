"""Run six.py for support seven, minimum prime five."""
from pathlib import Path
from math import prod
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import six
bases=six.bases
dmin=six.dmin
def lower(k,m):
    if k in (7,8):return 101
    if k<6:return dmin(k,m)
    assert k==6
    # H(5^a ... 19^f) <= 39/20, with smallest possible product 1616615.
    P=(5,7,11,13,17,19)
    assert 20*prod(P)<39*prod(p-1 for p in P)
    return prod(P)//20
six.bases=lambda lo,hi:[p for p in bases(max(lo,5),hi) if p<=5_000_000 or pow(2,p-1,p)==1]
six.dmin=lower

if __name__=='__main__':
    assert not six.verify(7,100)
    six.verify(7)
    six.verify(8)
    assert not six.verify(8,100)
    six.verify(9)
