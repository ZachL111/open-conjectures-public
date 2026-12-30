"""Exclude every pair of large levels in the root-coordinate table."""
LIMITS = ((5,137),(6,86),(7,64),(8,51),(9,42),(10,36),(11,32),
          (12,29),(13,26),(14,24),(15,22),(16,21),(17,19),(18,18))

def block(p, a):
    s = 2*p*p - 2*p + 2*a
    c = (2*a) % p
    D = 23*p**4 + 552*p**3 - 23*(2*s-5*p*p)**2 - 184*c*(p-c) - 4*s*s
    return s, D

def levels(p,q):
    tested = 0
    for a in range(1+p*(p-1)//2):
        s, A = block(p,a)
        if A < 0:
            continue
        for b in range(1+q*(q-1)//2):
            t, B = block(q,b)
            if B < 0:
                continue
            cmax = p+q-(q*q*a+p*p*b+p*q-1)//(p*q)
            for c in range(cmax+1):
                r = c % p
                u = c % q
                C = 92*(c*(p*q-c)-r*(p-r)-u*(q-u)) - 4*s*t
                assert C < 0 and C*C > A*B, (p,q,a,b,c,A,B,C)
                tested += 1
    print('Excluded pair', p,q, 'checks', tested)

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    for p,q in LIMITS:
        levels(p,q)
