"""Second certificate using the full pair of rows as the state."""
from crosscheck import direct, CLAIMS

for w, (start, coef) in CLAIMS.items():
    a = [0]
    it = direct(w)
    # a[n] for n>=2 is a matrix power with dimension 4**w.
    stop = max(start, len(coef)+2) + 4**w
    for n in range(1, stop):
        a.append(next(it))
        if n >= start and a[n] != sum(v*a[n-j] for j,v in enumerate(coef,1)):
            raise ArithmeticError((w,n))
    print(w, 'passed through', stop-1)
