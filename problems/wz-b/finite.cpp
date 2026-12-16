// Direct first differences of B(m,n) for k=m-n >=50.
// Uses the modular four-positive, three-negative recurrence developed in
// ../super-narayana/unimodality/c2/finite2.cpp, now on anti-reciprocal arrays.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <thread>
#include <vector>

using U=uint64_t;
using W=unsigned __int128;

void step(U* x,U* y,int limbs,int old,int degree,
          int a,int b,int c,int d,bool verify){
    // Expand previous coefficients by antisymmetry of (1-q)B.
    int top=degree/2;
    for(int i=old/2+1;i<=top;++i){
        U carry=1;
        for(int j=0;j<limbs;++j){
            W v=W(~x[(old-i)*limbs+j])+carry;
            x[i*limbs+j]=U(v);
            carry=U(v>>64);
        }
    }
    a*=limbs;b*=limbs;c*=limbs;d*=limbs;
    U flags=0;
    for(int i=0;i<=top;++i){
        U carry=3;
        for(int j=0;j<limbs;++j){
            W v=W(x[j])+x[j-a-b]+y[j-c]+y[j-d]+(~x[j-a])+(~x[j-b])
                +(~y[j-c-d])+carry;
            y[j]=U(v);
            carry=U(v>>64);
        }
        flags|=y[limbs-1];
        x+=limbs;y+=limbs;
    }
    if(verify && (flags>>63)){
        std::fprintf(stderr,"negative difference in degree %d\n",degree);
        std::exit(1);
    }
}

void run(int id,int count,int begin,int end){
    const int pad=4*end+6,maxlimbs=(7*end+6+191)/192;
    const int cap=(pad+end*end+4)*maxlimbs;
    std::vector<U> x(cap),y(cap),z(cap);
    const int base=pad*maxlimbs;
    U *p=x.data()+base,*b=y.data()+base,*r=z.data()+base;
    p[0]=1;
    int prevlimbs=1;
    for(int m=1;m<=end;++m){
        int limbs=(7*m+6+191)/192;
        int old=(m-1)*(m-1)+1;
        if(limbs>prevlimbs){
            for(int i=old/2;i>=0;--i){
                p[i*limbs+prevlimbs]=0;
                for(int j=prevlimbs-1;j>=0;--j)p[i*limbs+j]=p[i*prevlimbs+j];
            }
            prevlimbs=limbs;
        }
        step(p,b,limbs,old,m*m+1,2*m-1,2*m,m,m,true);
        std::swap(p,b);
        if(m<begin || m%count!=id)continue;
        std::copy_n(p,(1+(m*m+1)/2)*limbs,b);
        for(int n=0;n<m-50;++n){
            int k=m-n,d0=k*(3*n+k)+1;
            step(b,r,limbs,d0,d0+k-3*n-2,n+1,k,2*n+1,2*n+2,true);
            std::swap(b,r);
        }
        std::printf("m=%d checked %d\n",m,m-49);
        std::fflush(stdout);
    }
}

int main(int argc,char**argv){
    int begin=argc>1?std::atoi(argv[1]):50;
    int end=argc>2?std::atoi(argv[2]):599;
    int jobs=argc>3?std::atoi(argv[3]):3;
    if(begin<50||end<begin||end>700||jobs<1||jobs>6)return 2;
    std::vector<std::thread> pool;
    for(int id=0;id<jobs;++id)pool.emplace_back(run,id,jobs,begin,end);
    for(auto& t:pool)t.join();
}
