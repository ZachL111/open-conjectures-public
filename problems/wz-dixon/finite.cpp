// Lower differences of the symmetric Dixon quotient, l>=m>=n>=0, l<=199.
// Adapted from signed modular recurrence in ../wz-b/finite.cpp.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <thread>
#include <vector>
using namespace std;
using U=uint64_t;
using W=unsigned __int128;

int words(int l,int m,int n){
    return (2*(l+m+n)+12+63)/64;
}

void extend(U *p,int oldL,int L,int old,int top){
    // Previous first differences already checked through the lower half.
    if(oldL!=L){
        for(int i=old/2;i>=0;--i){
            for(int j=L-1;j>=oldL;--j)p[i*L+j]=0;
            for(int j=oldL-1;j>=0;--j)p[i*L+j]=p[i*oldL+j];
        }
    }
    for(int i=old/2+1;i<=top;++i){
        U carry=1;
        for(int j=0;j<L;++j){
            W v=i>old?0:W(~p[(old-i)*L+j])+carry;
            p[i*L+j]=U(v);carry=U(v>>64);
        }
    }
}

void step(U *p,U *r,int l,int m,int n,int oldL){
    int L=words(l,m,n),top=(l*l+m*m+n*n+1)/2;
    extend(p,oldL,L,l*l+m*m+(n-1)*(n-1)+1,top);
    int a=n*L,b=(2*n-1)*L,c=(l+m+n)*L,d=(l+n)*L,e=(m+n)*L;
    U sign=0;
    for(int i=0;i<=top*L;i+=L){
        U carry=5,nonzero=0;
        for(int j=i;j<i+L;++j){
            W t=W(p[j])+p[j-a]+p[j-b-c]+p[j-a-b-c]+r[j-d]+r[j-e]
                +(~p[j-b])+(~p[j-c])+(~p[j-a-b])+(~p[j-a-c])+(~r[j-d-e])+carry;
            r[j]=U(t);carry=U(t>>64);nonzero|=r[j];
        }
        sign|=r[i+L-1];
        if(l&&m&&i/L<=(l*l+m*m+n*n)/2&&!nonzero){
            if(l!=3||m!=1||n!=1||i!=5*L){
                fprintf(stderr,"unexpected equality %d %d %d %d\n",l,m,n,i/L);exit(1);
            }
            printf("equality 3 1 1 at 5\n");
        }
    }
    if(sign>>63){fprintf(stderr,"negative %d %d %d\n",l,m,n);exit(1);}
}

void run(int id,int jobs,int begin,int end){
    int maxL=words(end,end,end),pad=6*end*maxL;
    vector<U> x(pad+(2+end*end)*maxL),y(x.size());
    vector<U> b(pad+(3+3*end*end/2)*maxL),c(b.size());
    U* a=x.data()+pad,*s=y.data()+pad,*p=b.data()+pad,*r=c.data()+pad;
    *a=1;
    for(int l=1;l<=end;++l){
        step(a,s,0,0,l,words(l-1,0,0));swap(s,a);
        if(l<begin||l%jobs!=id)continue;
        U* f=p,*g=r;
        copy_n(a,words(l,0,0)*(1+(l*l+1)/2),f);
        // Keep the n=0 column in separate arrays.
        vector<U> t(pad+(2+end*end)*maxL),u(t.size());
        U* v=t.data()+pad,*w=u.data()+pad;
        copy_n(f,words(l,0,0)*(1+(l*l+1)/2),v);
        for(int m=1;m<=l;++m){
            step(v,w,l,0,m,words(l,m-1,0));swap(v,w);
            copy_n(v,words(l,m,0)*(1+(l*l+m*m+1)/2),f);
            for(int n=1;n<=m;++n){
                step(f,g,l,m,n,words(l,m,n-1));swap(f,g);
            }
        }
        printf("l=%03d triples %d\n",l,(l+1)*(l+2)/2);fflush(stdout);
    }
}

int main(int argc,char**argv){
    int begin=argc>1?atoi(argv[1]):1;
    int end=argc>2?atoi(argv[2]):199;
    int jobs=argc>3?atoi(argv[3]):3;
    if(begin<1||end<begin||end>199||jobs<1||jobs>6)return 2;
    vector<thread> pool;
    for(int i=0;i<jobs;++i)pool.emplace_back(run,i,jobs,begin,end);
    for(auto& t:pool)t.join();
}
