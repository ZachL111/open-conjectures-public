"""Integer certificate for the one-step comparison and final exponent."""
from math import factorial

def up(a,b):
    return (a+b-1)//b

h, M, Q = 40,20,10**15
N=h*M
# Upper bounds on Poisson masses of rounded jumps, in units of Q^-1.
c=[(j,j*up(Q*(2*j-1),2*(j-1)*j)) for j in range(h+1,5*h+1)]
q=[Q//5]
for r in range(1,5*N+1):
    q.append(up(sum(v*q[r-j] for j,v in c if j<=r),r*Q))
assert sum(q)<2*Q
# R = 15*Q times the matrix of upper bounds, tail included.
R=15*Q
A=[]
for i in range(N+1):
    a=[0]*(N+1)
    a[up(i,5)] = q[0]*(1 if 100*i<=83*h else 225 if i>=4*h else 15)
    for r in range(1,5*N-i+1):
        a[up(i+r,5)]+=15*q[r]
    a[N]+=R//100000
    A.append([(j,u) for j,u in enumerate(a) if u])
def step(w):
    return [sum(u*w[j] for j,u in row) for row in A]

# Find a monotone comparison vector. Only the final test uses it.
w=[10**9]*(N+1)
for _ in range(24):
    v=step(w)
    w=[up(x*10**9,v[0]) for x in v]
    for i in range(1,N+1):
        w[i]=max(w[i],w[i-1])
assert 0<w[0]<=w[-1]
assert all(x<=y for x,y in zip(w,w[1:]))
v=step(w)
assert all(10000*x<=9285*R*y for x,y in zip(v,w))
print('rows',len(w),'endpoints',w[0],w[-1])
print('largest row ratio rounded up / 10^9',max(up(10**9*x,R*y) for x,y in zip(v,w)))
# e>2.718, e^2<8, 64*exp(-16)<1e-5.
assert sum(factorial(8)//factorial(i) for i in range(9))*1000 > 2718*factorial(8)
assert 64*100000*1000**16 < 2718**16
assert 8*factorial(10)**2 > (sum(factorial(10)//factorial(i) for i in range(11))+1)**2
assert 8**20*3 < 3**40
# 0.929^(499/500) < 5^(-1/22).
assert 929**(499*22)*5**500 < 1000**(499*22)
print('tail and final exponent pass')
