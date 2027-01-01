"""A positive ten-state example. No third-party dependencies."""
from fractions import Fraction as F
from math import prod, log

p = [199,171,140,134,160,192,209,215,215,211]
q = [66,88,106,96,72,57,52,51,51,55]
n = len(p)
U,V = prod(p),prod(q)
L = [[0]*n for _ in range(n)]
for i in range(n):
    L[i][i] = -p[i]-q[i-1]
    L[i][(i+1)%n] = p[i]
    L[(i+1)%n][i] = q[i]

# Newton's identities for det(s I - L), in descending powers.
X = [[int(i==j) for j in range(n)] for i in range(n)]
traces, D = [0], [1]
for i in range(1,n+1):
    X = [[sum(a*b for a,b in zip(row,col)) for col in zip(*L)] for row in X]
    traces.append(sum(X[j][j] for j in range(n)))
    value, remainder = divmod(-sum(traces[k]*D[i-k] for k in range(1,i+1)),i)
    if remainder:
        raise AssertionError('nonintegral characteristic coefficient')
    D.append(value)
if D[-1] or min(D[:-1]) <= 0:
    raise AssertionError('characteristic polynomial')

# det(s I - L_z) = det(s I - L) - U(exp(z)-1) - V(exp(-z)-1).
C1 = F(U-V,D[-2])
C2 = (U+V-2*D[-3]*C1**2)/D[-2]
S = 1-6*(D[-3]*C2+D[-4]*C1**2)/D[-2]
if not (U>V>0 and F(-684,10**6)<S<F(-683,10**6)):
    raise AssertionError('example did not meet strict rational bounds')
print('U/V =',F(U,V))
print('C3/C1 =',S)
print('For orientation only: A = %.9f, C3/C1 = %.10f' % (log(U/V),float(S)))
