"""Machine input for finite.cpp."""
from cases import data,verify,D,profile
for i,(a,b) in enumerate(data,1):
    verify(a,b)
    c=profile(a,b)
    print(i,max(a),D(a,b),c.count(-1),max(c),len(a),*a,*b)
