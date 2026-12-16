"""Strict first differences at small tilts, with M below 18."""
from params import L,M
if not __debug__:raise RuntimeError('Assertions required')


def test():
    assert L%2==0
    N=(4*1645*M*M+500)//1000
    for a in range(L//2+1):
        b=L-a
        v=[1]+[0]*N
        for j in [1,1,1,*range(2,b+1),*list(range(2,a+1))*3,
                  *list(range(max(2,4*a+1),b+1))*3]:
            for r in range(j,N+1):v[r]+=v[r-j]
        cost=0
        for r in range(1,N+1):
            if r>b:cost+=v[r-b-1]
            if r>L:cost+=v[r-L-1]
            assert v[r]>cost
    print('Low degree bounds through',N)


if __name__=='__main__':test()
