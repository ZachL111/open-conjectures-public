"""Recount affine images of the 11-partial section modulo motions preserving all null differences."""
from eleven import points
from itertools import product
from collections import Counter
P=11
X={tuple(t%P for t in x):x for x in points()}
def dot(x,y):
 return sum(i*j for i,j in zip(x,y))%P
def cross(x,y):
 a,b,c=x
 d,e,f=y
 return ((b*f-c*e)%P,(c*d-a*f)%P,(a*e-b*d)%P)
def ortho():
 V=[x for x in X if dot(x,x)==1]
 for i in V:
  for j in V:
   if dot(i,j)==0:
    k=cross(i,j)
    yield (i,j,k)
    yield (i,j,tuple((-v)%P for v in k))
def transform(T,x):
 a,b,c=x
 return tuple((u*a+v*b+w*c)%P for u,v,w in T)
def null_measure(x,u):
 y=X[tuple((a+b)%P for a,b in zip(x,u))]
 q=sum((a-b)**2 for a,b in zip(X[x],y))
 assert q%P==0
 return q//P%P
if __name__=='__main__':
 U=[x for x in X if any(x) and dot(x,x)==0]
 D={(x,u):null_measure(x,u) for x in X for u in U}
 print('null directions with scalars',len(U))
 dist=Counter(len({D[x,u] for u in U}) for x in X)
 print('number of distinct values at each vertex',sorted(dist.items()))
 print('values at zero',set(D[(0,0,0),u] for u in U))
 M=list(ortho())
 print('orthogonal group',len(M))
 for x in [(1,0,0),(1,1,0),(2,0,0)]:
  M=[A for A in M if all(D[transform(A,x),transform(A,u)]==D[x,u] for u in U)]
  print(x,'stabilizer candidates',len(M))
