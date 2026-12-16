"""Separate (117) products by total gamma index. Python 3.8+."""
import sys
import check


def scan(limit):
    check.bits = 8*(limit+1)
    q = 1 << check.bits
    g = check.gaussian
    cases = 0
    for n in range(2,limit+1):
        for m in range(n-1):
            r = n-m
            row = [[] for _ in range(r+1)]
            for i in range(r//2+1):
                a, rem = divmod(g(2*m,m)*g(2*i,i),g(m+i,i))
                if rem:
                    raise ArithmeticError((m,i))
                factor = (a*g(r,2*i)) << (check.bits*i*(m+i))
                for k in range(i,r-i+1):
                    row[k].append(factor*g(r-2*i,k-i))
            for k in range(r+1):
                if sum(row[k])*g(n,m) != g(2*m,m)*g(n,k)*g(n,k+m):
                    raise ArithmeticError((m,n,k))
            for k in range(1,r//2+1):
                d = m*m+2*k*(r-k)
                def conv(x,y,t):
                    return sum(x[i]*y[t-i] for i in range(max(0,t-len(y)+1),min(len(x),t+1)))
                for t in range(2*k+1):
                    a = conv(row[k],row[k],t)
                    b = conv(row[k-1],row[k+1],t)
                    # Nonnegative input digits are below q/2. A negative
                    # coefficient creates a high bit at its first occurrence.
                    c = a-b
                    if c < 0 or c & (((q**(2*d+1)-1)//(q-1)) << (check.bits-1)):
                        raise ArithmeticError((n,m,k,t))
                    cases += 1
    print('n <=',limit,'groups',cases,'all nonnegative')


if __name__ == '__main__':
    scan(int(sys.argv[1]) if len(sys.argv)>1 else 16)
