"""Exact binary obstruction for a Golay subset with distances eight and twelve."""
from itertools import combinations

def wt(n):
    return bin(n).count("1")

def messages():
    rows=[0]
    for i in range(11):
        rows.extend([x^(int("101011100011",2)<<i) for x in rows])
    rows=[x+((wt(x)&1)<<23) for x in rows]
    return rows+[x^((1<<24)-1) for x in rows]

def bits(indices):
    return sum(1<<i for i in indices)

def support(x):
    while x:
        m=x&-x
        yield m.bit_length()-1
        x-=m

class Span:
    def __init__(self):
        self.data={}
    def reduce(self,x,c=0):
        while x:
            k=x.bit_length()-1
            if k not in self.data:break
            u,v=self.data[k]
            x^=u;c^=v
        return x,c
    def add(self,x,c=0):
        u,v=self.reduce(x,c)
        if u:self.data[u.bit_length()-1]=u,v
        return u,v
    def __len__(self):
        return len(self.data)

def construct():
    words=messages()
    assert len(set(words))==4096
    I=range(4096)
    assert set(wt(x) for x in words)=={0,8,12,16,24}
    masks=[bits(j for j in I if (j>>i)&1) for i in range(12)]
    def translate(v,i):
        k=1<<i
        return ((v&masks[i])>>k)|((v<<k)&masks[i])
    def anf(v):
        for i in range(12):
            v^=(v<<(1<<i))&masks[i]
        return v
    q=bits(i for i,x in enumerate(words) if wt(x) in (0,16))
    rows=[q]
    for i in range(12):
        rows.extend([translate(v,i) for v in rows])
    # Low-degree flag. Row coefficients are retained in a 4096-bit mask.
    V=Span()
    basis=[]
    for i,f in enumerate(rows):
        if V.add(f,1<<i)[0]:basis.append(i)
    print("rank",len(V))
    assert len(V)==256
    def form(c,d):
        r=0
        for i in support(c):r^=rows[i]
        return wt(r&d)&1
    # Every row has diagonal value one, so the all-ones function is characteristic.
    # Filter by annihilating monomials of degree at least five.
    hi=bits(i for i in I if wt(i)>=5)
    bad=bits(i for i in I if (i>>11) and wt(i)>2)
    U=Span();A=[]
    for i in basis:
        x,c=U.add(anf(rows[i])&hi,1<<i)
        if not x:
            y=0
            for j in support(c):y^=rows[j]
            assert not anf(y)&(hi|bad)
            A.append((y,c))
    print("degree <=4",len(A))
    one=(1<<4096)-1
    low=[one]+masks+[x&y for x,y in combinations(masks[:11],2)]
    R=[]
    for f in low:
        x,c=V.reduce(f)
        assert not x
        R.append(c)
    for i,c in enumerate(R):
        for d in R:
            assert not form(c,d)
    for y,c in A:
        assert not form(R[0],c)
    print("low isotropic",len(R))
    return rows,A,form,low,R

def verify():
    rows,A,form,low,R=construct()
    # A functional on binary functions taking each product fg to its
    # form value would be linear. Exhibit inconsistency by elimination.
    P=Span()
    for i,(f,c) in enumerate(A):
        for j,(g,d) in enumerate(A[:i+1]):
            a,b=P.add(f&g,form(c,d))
            if not a and b:
                print("incompatibility",i,j,len(P))
                return
    raise ArithmeticError("no obstruction found")

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    verify()
