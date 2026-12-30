"""Exact arithmetic for the extra-shell and subsampling reductions."""
from fractions import Fraction as Q
from model import CASES


def disagreement(i, j, d):
    x = Q(9,2) - Q(i*i,6)
    y = Q(9,2) - Q(j*j,6)
    v = d - Q((i-j)**2,6)
    c = (x+y-v)/2
    J, K = (30*x-69)/2, (30*y-69)/2
    H = (3*x*y + 6*c*c - Q(69,4) - (J+K)/2)/4
    D = J + K - 2*H
    T = (9*v*v-30*v)/12
    if T < 0:
        return None
    return 30*v - D - 2*T


def possibilities():
    for a in range(3):
        for e in range(142):
            n0 = 139+e-2*a
            for k in range(e+1):
                if a == 2 and k != e:
                    continue
                # l counts the less numerous nonzero sign.
                for l in ([0] if a else range((e-k)//2+1)):
                    r = e-k-l
                    z = (37*k*(k-1) + 66*k*(l+r)
                         + 41*(l*(l-1)+r*(r-1)) + 70*l*r)
                    cap = e*e//4
                    if z > (276-n0)*cap:
                        continue
                    n1 = 276 if not cap else 276-(z+cap-1)//cap
                    for n in range(n0, n1+1):
                        yield a,e,n


def bound(a, e, n, size):
    M = 301-a-e
    h = M-n
    z = e*(n+2*h)+Q(3*e*e,2)+3*e
    if a == 1:
        z += -h + Q(3,2)
    q = (Q(301*301,2) - z)/(M*M)
    return q + (Q(7,2) - Q(n,M) - q)*Q(M-size,size*(M-1))


def main():
    if not __debug__:
        raise RuntimeError('Run Python with assertions enabled.')
    for i,j,u,v in ((0,0,74,102), (0,2,66,98), (2,2,82,114), (2,-2,None,70)):
        assert (disagreement(i,j,4),disagreement(i,j,6)) == (u,v)
    P = set(possibilities())
    assert [max(e for b,e,n in P if b == a) for a in range(3)] == [10,10,8]
    assert min(301-a-e for a,e,n in P) == 290
    data = {290:[],291:[], 293:[], 296:[]}
    for a,e,n in P:
        M = 301-a-e
        size = max(s for s in data if s <= M)
        q = bound(a,e,n,size)
        data[size].append((n-(M-size),n,q))
        for u in range(n-(M-size),n+1):
            assert any(size == m and lo <= u <= hi and q <= w for m,lo,hi,w in CASES)
    for s,rows in data.items():
        print('size',s,'selected-frame range',min(x[0] for x in rows),max(x[1] for x in rows),
              'mean-square bound',max(x[2] for x in rows))


if __name__ == '__main__':
    main()
