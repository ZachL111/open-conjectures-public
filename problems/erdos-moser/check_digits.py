"""Independent small checks for the analytic congruences in main.tex."""
from math import gcd, lcm, isqrt, prod
def primes_to(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]
def v(n,p):
    assert n
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e
D=lcm(*range(1,5001))
B=prod(primes_to(5000))
phi=prod(p-1 for p in primes_to(5000))
assert 10**2170 < D < 10**2171
assert 2*D*B**2 > phi*10**4305
print('D has 2171 digits, density below 10^-4305')
blocks=pairs=units=0
for p in primes_to(37)[1:]:
    for k in range(2,62,2):
        b=v(k,p)
        for t in (p,3*p,p*p):
            m=(t+3)//2
            mod=p**(v(t,p)+b)
            S=sum(pow(i,k,mod) for i in range(t))%mod
            want=0 if k%(p-1) else (p-1)*(t//p)
            assert (S-want)%mod==0
            blocks+=1
            F=sum(pow(i,k,mod) for i in range(m))-pow(m,k,mod)
            assert (S-2*F-pow(2,1-k,mod)*(pow(3,k,mod)-1))%mod==0
            pairs+=1
for p in (5,7,11,13,17,23,37,101,1009):
    w=v(3**(p-1)-1,p)
    for b in range(6):
        for h in range(b+1):
            k=(p-1)*p**b*7
            if v(k,p)!=b:continue
            # Compare the two normalized expressions for the leading digits.
            A=b+w+1
            M=p**(h+1)
            orig=(pow(3,k,p**(A+h))-1)//p**(A-1)
            H=(p-1)*p**h
            lifted=(pow(3,H,p**(2*h+w+1))-1)//p**(h+w)
            assert (orig-(k//H//p**(b-h))*lifted)%M==0
            units+=1
print(f'{blocks} block sums, {pairs} reflection checks, {units} unit-digit checks')
