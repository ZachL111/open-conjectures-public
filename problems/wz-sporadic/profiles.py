from cases import data,verify,profile
for i,(a,b) in enumerate(data,1):
    verify(a,b)
    c=profile(a,b)
    print(i,len(c),*c)
