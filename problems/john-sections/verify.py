"""Reproduce the checks for Sharp central sections in John's position.

Standard library only. Decimal tests use 70-digit working precision, not
interval arithmetic. Projection and partition tests use rational arithmetic.
"""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from math import prod
from random import Random
getcontext().prec = 70


def scalar_checks():
    count = 0
    for n in [*range(1, 31), 50, 100, 1000, 10**6, 10**10]:
        d = D(n)
        h = d + 1
        ell = h.ln()
        L = ell/d
        alpha = 1/h
        t = (ell+L-1)/d**2
        B = t*d
        assert 0 < B <= 1/(3*h).sqrt()
        assert (ell+L-1)*(1-L) >= D('0.1')
        assert (1-B)*(1-L) >= D('0.1')
        cap = 1 + D('1.75')*d.sqrt()
        xs = [D(i)/24 for i in range(1, 25)] + [
            alpha*j for j in [D('1e-5'), D('0.999999'), D(1), D('1.000001')]]
        ys = [D(i)/16 for i in range(1,17)] + [alpha,cap,1+(cap-1)/2]
        for x in xs:
            A = t*(h-1/x)
            Z = (1-x)*(x-alpha)**2/((1-B)*x+t*(1-x))
            for y in ys+[x]:
                residual = -x*x.ln() + 2*(x*(x/y).ln()+y-x) - L*(1-x)-A*(1-y)**2
                assert residual + D('1e-57') >= max(Z/10, (y-x)**2/(100*(1+d.sqrt())))
                if x == y and x in (alpha, 1):
                    assert abs(residual) < D('1e-58')
                count += 1
    print('Scalar tests at 70 decimal digits:', count)


def dot(u,v):
    return sum(x*y for x,y in zip(u,v))


def weighted_frames():
    # A union of two orthonormal bases fixing the constant direction.
    # Give the second basis a different mass by weighting 1/7 and 6/7.
    rand = Random(20261217)
    checks = 0
    for N in range(3, 15):
        r = [rand.randrange(-8,9) for _ in range(N-1)]
        r.append(-sum(r))
        unit = [[F(i==j) for i in range(N)] for j in range(N)]
        reflection = [[s-2*dot(u,r)*v/dot(r,r) for s,v in zip(u,r)]
                      for u in unit]
        vec = unit+reflection
        a = [F(1,7)]*N+[F(6,7)]*N
        assert all(dot(u,u)==sum(u)==1 for u in vec)
        for i in range(N):
            for j in range(N):
                assert sum(w*u[i]*u[j] for w,u in zip(a,vec)) == (i==j)
        for k in range(2,N):
            h = N-k+1
            def proj(u):
                return u[:k-1]+[sum(u[k-1:])/h]*h
            x = [dot(proj(u),proj(u)) for u in vec]
            assert all(0 < z <= 1 for z in x)
            assert dot(a,x)==k
            for b in unit+[proj([F(rand.randrange(-10,11)) for i in range(N)])]:
                b = proj(b)
                q = [dot(b,u)**2 for u in vec]
                assert dot(a,q)==dot(b,b)
                assert sum(w*(h-1/z)*v for w,z,v in zip(a,x,q)) >= 0
                checks += 1
    print('Exact weighted projection checks:', checks)


def partitions(n,cap):
    if n == 0:
        yield ()
    for a in range(min(n,cap),0,-1):
        for tail in partitions(n-a,a):
            yield (a,)+tail


def sections():
    count = 0
    for N in range(3,31):
        for blocks in partitions(N,N):
            if not 1 < len(blocks) < N:
                continue
            # On a subspace constant within blocks, exponential rates are
            # square roots of block sizes. The normalized volume squared
            # is h divided by the product of the block sizes.
            h = N-len(blocks)+1
            squared = F(h,prod(blocks))
            assert 0<squared<=1
            assert (squared==1) == (blocks[0]==h)
            count+=1
    print('Exact block-section checks:',count)
    eps = D('1e-22')
    checks = 0
    for h in map(D,[2,3,4,8,24,120,1000]):
        for m in map(D,[1,2,3,10,25,100,1000]):
            z = ((h-1)/h).sqrt()
            gram = 1 + eps**2*(1/h+1/m)
            delta = (2*(gram-1)/gram).sqrt()
            V = gram.sqrt()*(1+h*eps*z/(m*(1+eps*z)))**(-int(m))
            target = (h*(h-1)/(2*(1/h+1/m))).sqrt()
            assert 0<V<1 and abs((1-V)/(delta*target)-1) < D('1e-16')
            checks+=1
    print('First variation checks at 70 decimal digits:',checks)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    scalar_checks()
    weighted_frames()
    sections()
