from explore import A,B
L=120
M=18
if __name__=='__main__':
    print(L,M)
    for row,d in ((A,-1),(B,1)):
        for i,j in row:print(i,j,d)
