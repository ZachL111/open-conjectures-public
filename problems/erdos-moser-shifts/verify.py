"""Exact checks of examples of the identities and the exponent margins."""
from fractions import Fraction as Q

eps = Q(1,200)
assert Q(18,5)*(Q(1,4)+3*eps/2) == Q(927,1000) < 1-2*eps
assert 96*eps == Q(48,100) < Q(1,2)-eps
rows = [(1,-1,1),(1,1,2),(2,-1,2),(2,1,4)]
tests = 0
for M in range(-1,20000,2):
    values = []
    for s,d,c in rows:
        b=s*M+c+d
        if b <= 0:
            values.append(None)
            continue
        A=Q(b,s)
        B=Q(2*b-c,s)
        assert B.denominator == 1 and (b-c-d)==M*s
        for p in (5,11,43,1009):
            m=A*(p-1)**2+B*(p-1)+M
            assert m.denominator==1 and m%2==1
            assert s*m+d==b*p*p-c*p
            tests+=1
        values.append(B*B/A)
    if M==-1:
        assert values==[None,Q(2),None,Q(2,3)]
    else:
        a,b,c,d=values
        assert a<c<d<b
print(f"{tests} exact shift identities passed")
print("Equal-residue ratios checked for 10001 odd offsets")
print("Strict exponent margins 0.015 and 0.063 verified exactly")
