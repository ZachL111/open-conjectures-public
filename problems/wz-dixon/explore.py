"""Investigate the Dixon quotient in arXiv:2502.03993v2, page 5."""
def tuples(l,m,n):
    return [l+m+n,2*l,2*m,2*n],[l,m,n,l+m,m+n,n+l]
def profile(l,m,n):
    a,b=tuples(l,m,n)
    return [sum(t>=j for t in b)-sum(t>=j for t in a) for j in range(1,max(a)+1)]
