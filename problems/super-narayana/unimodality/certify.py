"""Finite certificate for the k=2 boundary strip, using only Python integers."""
from itertools import combinations_with_replacement


def times(a,b):
    v = [0]*(len(a)+len(b)-1)
    for i,c in enumerate(a):
        for j,d in enumerate(b):
            v[i+j] += c*d
    return v


def g(n):
    # Partitions inside 2 by (n-2), read up to symmetry.
    return [1 + min(i,2*n-4-i)//2 for i in range(2*n-3)]


def divide(a, divisor):
    # Return low-degree polynomial quotient and high-degree residual.
    v = a[:]
    length = len(a)-len(divisor)+1
    for i in range(length):
        for j,c in enumerate(divisor[1:],1):
            v[i+j] -= c*v[i]
    return v[:length], tuple(v[length:])


def witness(m,r):
    d = g(4)
    target = times(g(r),g(m+r))

    def signature(v):
        # All numerators use the symmetry center of target.
        l = len(target)-len(v)
        if l<0 or l%2 or v!=v[::-1]:
            raise ValueError('incompatible symmetry centers')
        side = [0]*(l//2)
        q,rem = divide(side+v+side,d)
        partial = [q[i]-(q[i-1-m%2] if i>m%2 else 0)
                   for i in range(len(q)//2+1)]
        return rem, partial

    rem,partial = signature(target)
    if rem==(0,)*4 and min(partial)>=0:
        return ()
    coeff = {}
    for a in range(2-m%2,25,2):
        if m+1+a > len(target):
            break
        coeff[a] = signature(times([1]*(m+2),[1]*a))
    for b in range(1,min(10,4*r-6),2):
        coeff[-b] = signature(times(g(m+2),[1]*b))
    for count in (1,2):
        for choice in combinations_with_replacement(coeff,count):
            if any(x!=sum(coeff[c][0][j] for c in choice) for j,x in enumerate(rem)):
                continue
            if all(x>=sum(coeff[c][1][j] for c in choice) for j,x in enumerate(partial)):
                return choice
    raise ArithmeticError((m,r,'no witness'))


if __name__=='__main__':
    cases = {(m,r):witness(m,r) for m in range(168) for r in range(4,20)}
    print('Certified base pairs:',len(cases))
    for i in range(3):
        print('Witnesses with',i,'corrections:',sum(len(v)==i for v in cases.values()))
