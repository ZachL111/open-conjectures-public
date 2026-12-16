def test(a,b,k,t):
    r = k/t
    g = [float(i==0) for i in range(-a,b+1)]
    for _ in range(k):
        u = [0.]
        f = [0.]
        for j in range(-a,b+1):
            c = 4.**-j
            left = 2*c if j>-a else 0.
            d = r + c + left*(1-u[-1])
            u.append(c/d)
            f.append((r*g[j+a] + left*f[-1])/d)
        v = 0.
        for j in reversed(range(len(g))):
            v = g[j] = u[j+1]*v + f[j+1]
    return v
if __name__=='__main__':
    for k in (32,64,128,256):
        print(k, max((test(40,3,k,j/100.),j/100) for j in range(10,160)))
