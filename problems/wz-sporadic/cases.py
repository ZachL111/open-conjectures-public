"""Bober's Table 2 in arXiv:0709.1977, rows 1 to 52, grouped by profile."""
import json
from pathlib import Path
from fractions import Fraction as F

data=json.loads(Path(__file__).with_name("cases.json").read_text())
def profile(a,b):
    return [sum(t>=j for t in b)-sum(t>=j for t in a) for j in range(1,max(a)+1)]
def D(a,b):
    return (sum(t*t for t in a)-sum(t*t for t in b))//2
def verify(a,b):
    c=profile(a,b)
    assert len(b)==len(a)+1 and len(c)==max(a+b)
    assert sum(a)==sum(b) and c[0]==1 and c[-1]==min(c)==-1 and max(c)<=3
    assert all(sum(c[:j])>=0 for j in range(len(c)))
    assert all(0<=sum(int(t*x) for t in a)-sum(int(t*x) for t in b)<=1
               for x in {F(j,t) for t in a+b for j in range(t+1)})
    assert D(a,b)<=len(c)**2//2

if __name__=='__main__':
    assert len(data)==52
    for i,(a,b) in enumerate(data):
        verify(a,b)
        c=profile(a,b)
        A=max(a)
        count=c.count(-1)
        print(i+1,A,sum(a),''.join(str(t) if t>=0 else '-' for t in c),D(a,b),count)
