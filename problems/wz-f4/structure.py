"""Exact cell decomposition for the Landau and length inequalities."""
from fractions import Fraction as F
from explore import endpoints,A,B
from params import L
if not __debug__:raise RuntimeError('Assertions required')


def landau():
    # Slice the arrangement of integer levels by the first coordinate.
    lines={(i,j,k) for i,j in A+B for k in range(i+j+1)}
    cuts={F(0),F(1)}
    for i,j,k in lines:
        for a,b,c in lines:
            D=i*b-a*j
            if not D:continue
            x,y=F(k*b-j*c,D),F(i*c-k*a,D)
            if 0<=x<=1 and 0<=y<=1:cuts.add(x)
    pts=sorted(cuts)
    cuts.update((x+y)/2 for x,y in zip(pts,pts[1:]))
    count=0
    for x in cuts:
        levels={(k-i*x)/j for i,j,k in lines if j}
        for y in levels:
            if 0<=y<=1:
                a,b=endpoints(x,y)
                assert sum(map(int,a))>=sum(map(int,b))
                count+=1
    print('Landau slices',len(cuts),'levels',count)


def lengths():
    # Sort lengths for fixed total m+n, adding endpoints for the bounds.
    forms=A+B+[(0,0),(4,0)]
    pts={F(0),F(1)}
    for i,j in forms:
        for a,b in forms:
            slope=i-j-a+b
            if slope:
                x=F(b-j,slope)
                if 0<x<1:pts.add(x)
    pts=sorted(pts)
    for l,r in zip(pts,pts[1:]):
        for m in (l,(l+r)/2,r):
            n=1-m
            a,b=endpoints(m,n)
            assert sum(a)==sum(b)
            assert (sum(i*i for i in a)-sum(i*i for i in b))/2==12*(m*m+n*n)
            assert max(a+b)==6
            # Cumulative sum and total negative mass are continuous and
            # affine on each interval for the sorted endpoint list.
            height,negative=0,0
            z=sorted(set(i*m+j*n for i,j in forms))
            for x,y in zip(z,z[1:]):
                c=sum(v>=y for v in b)-sum(v>=y for v in a)
                height+=c*(y-x)
                negative+=max(-c,0)*(y-x)
                assert height>=0 and -2<=c<=4
                if y<=1:assert c>=-1
                if y<=max(m,n):
                    assert c>=1
                    if y<=min(m,n) or x>=4*min(m,n):assert c==4
                if x==0:assert c==4
            assert height==0 and negative<=6
    print('Length chambers',len(pts)-1)


def variance():
    N0=6*L
    scale=4096
    N=6*scale
    a,b=endpoints(0,scale)
    for i in range(1,scale+1):
        c,d=endpoints(i,scale-i)
        lo=sum(min(j,t)**3 for j,t in zip(a,c))-sum(max(j,t)**3 for j,t in zip(b,d))
        hi=sum(max(j,t)**3 for j,t in zip(a,c))-sum(min(j,t)**3 for j,t in zip(b,d))
        assert 5*lo*N0>=22*36*N**3
        assert F(hi,36*N**3)+F(1,24*N0)<F('.028')
        a,b=c,d
    print('Variance enclosures passed')


if __name__=='__main__':
    landau()
    lengths()
    variance()
