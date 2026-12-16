"""Second check using a single common denominator and no rounding."""
a, b, k, lam = 40, 3, 256, 310
J = range(-a, b+1)
# Scale row j by 4^max(j,0) to obtain integer entries.
r = [4**max(-j,0) for j in J]
l = [0] + [2*z for z in r[1:]]
w = [lam*4**max(j,0) for j in J]
d = [x+y+z for x,y,z in zip(l,r,w)]
# Trailing principal minors. First adjugate row uses the upper entries.
n = len(J)
h = [0]*n + [1]
for i in reversed(range(n)):
    h[i] = d[i]*h[i+1] - (r[i]*l[i+1]*h[i+2] if i+1<n else 0)
D = h[0]
p = [int(j==0) for j in J]
for _ in range(k):
    x = 0
    for i in reversed(range(n)):
        x = w[i]*p[i]*h[i+1]+r[i]*x
    # Recover all remaining entries in increasing order.
    q = [x]
    for i in range(n):
        y, rem = divmod(d[i]*q[i]-l[i]*q[i-1]-w[i]*p[i]*D,r[i])
        assert rem == 0 and y >= 0
        q.append(y)
    assert q.pop() == 0
    p = q
den = D**k
print("Exact numerator and denominator bit counts", p[0].bit_length(), den.bit_length())
print("Floor at 12 decimal places", p[0]*10**12//den)
assert p[0]*10000 > den*3393
assert (p[0]<<32) >= den*1457492055
print("All integer equations and comparison with the rounded lower bound passed.")
