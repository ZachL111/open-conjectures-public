from itertools import product


def complexity(w):
    for j in range(1,len(w)+1):
        if any(w[s:s+len(w)-j]==w[j:] for s in range(j)):
            return j


def cases(d):
    remaining = set()
    for p in range(1,d+1):
        for h in range(d+1-p):
            for data in product(range(d+1),repeat=h+p+1):
                if data[0]!=0 or any(data[i]>1+max(data[:i]) for i in range(1,len(data))):
                    continue
                run = data[:h]+data[h:h+p]*d
                for t in range(d,len(run)):
                    w = run[:t]+data[-1:]
                    if complexity(w)<=d:
                        continue
                    if any(complexity(tuple(mask>>i&1 for i in w))>d
                           for mask in range(1,1<<max(w))):
                        continue
                    remaining.add(''.join(map(str,w)))
    return sorted(remaining,key=lambda x:(len(x),x))


if __name__=='__main__':
    for w in cases(4):
        if len(set(w))<4:
            print(w)
