from forms import arguments
A={3:100,4:75}
M=12
if __name__=='__main__':
    for k in A:
        print(k,A[k],M)
        for j in range(2):
            t=[arguments(k,*v)[j] for v in [(1,0,0),(0,1,0),(0,0,1)]]
            for x,y,z in zip(*t):print(x,y,z,2*j-1)
