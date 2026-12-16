"""Cross-check 208 small dilations by direct polynomial arithmetic."""
from cases import data
from pathlib import Path

def direct(a,b,n):
    d=(sum(x*x for x in a)-sum(x*x for x in b))*n*n//2
    p=[1]+[0]*d
    for x in b:
        for j in range(1,x*n+1):
            for k in range(j,d+1):p[k]+=p[k-j]
    for x in a:
        for j in range(1,x*n+1):
            for k in range(d,j-1,-1):p[k]-=p[k-j]
    assert p==p[::-1] and p[0]==1 and min(p)>=0
    def unimodal(q):return all(q[j]>=q[j-1] for j in range(1,(len(q)+1)//2))
    assert unimodal([u+v for u,v in zip([0]+p,p+[0])])
    ties=[j for j in range(1,d//2+1) if p[j]==p[j-1]]
    return unimodal(p),ties

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    bad=[]
    found=[]
    for i,(a,b) in enumerate(data,1):
        for n in range(1,5):
            ok,ties=direct(a,b,n)
            if not ok:bad.append((i,n))
            if n>=2:
                assert ties[0]==1
                found.extend(f"row {i:02d} n={n} tie {j}" for j in ties[1:])
    assert bad==[(i,1) for i in (1,2,3,5,6,10,11,12,23,24,32,39,40,44,50,52)]
    expected=[s for s in Path(__file__).with_name("finite.log").read_text().splitlines() if " tie " in s]
    assert sorted(found)==expected
    print("Direct small-case checks passed, including",len(found),"extra ties")
