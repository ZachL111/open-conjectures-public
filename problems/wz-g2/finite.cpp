// The G2 quotient A(m,n), by one-coordinate recurrences.
// Modular first differences and complements follow ../wz-dixon/finite.cpp.
// Bound: at most 6(m+n) binomial factors in the G2 constant term.
#include <algorithm>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <thread>
#include <vector>
using namespace std;
using U=uint64_t;
using W=unsigned __int128;
int digits(int s){return (6*s+3+63)/64;}
int deg(int m,int n){return 3*(m*m+n*n);}

// Increase the digit count and reflect the previous completed polynomial.
void extend(U* p,int oldL,int L,int old,int top){
    if(oldL!=L)for(int i=old/2;i>=0;--i){
        for(int j=L-1;j>=oldL;--j)p[i*L+j]=0;
        for(int j=oldL-1;j>=0;--j)p[i*L+j]=p[i*oldL+j];
    }
    for(int i=old/2+1;i<=top;++i){
        U carry=1;
        for(int j=0;j<L;++j){
            W v=i>old?0:W(~p[(old-i)*L+j])+carry;
            p[i*L+j]=U(v);carry=U(v>>64);
        }
    }
}
void step(U*& p,U*& r,int m,int n){
    const int s=m+n,L=digits(s),D=deg(m,n),top=(D+1)/2;
    int old=m?deg(m-1,n)+1:deg(0,n-1)+1;
    extend(p,digits(s-1),L,old,top);
    // (1-q^(3s-1))(1-q^(3s-2)) / ((1-q^d)(1-q^e)).
    int a=(3*s-1)*L,b=(3*s-2)*L,d=(m?2*s+n:n)*L,e=(m?2*s+n-1:n)*L;
    for(int i=0;i<=top*L;i+=L){
        U c=3;
        for(int j=i;j<i+L;++j){
            W v=W(p[j])+p[j-a-b]+r[j-d]+r[j-e]+(~p[j-a])+(~p[j-b])+(~r[j-d-e])+c;
            r[j]=U(v);c=U(v>>64);
        }
    }
    // 1+q^s+q^(2s).
    for(int i=0;i<=top*L;i+=L){
        U c=0;
        for(int j=i;j<i+L;++j){
            W v=W(r[j])+r[j-s*L]+r[j-2*s*L]+c;
            p[j]=U(v);c=U(v>>64);
        }
    }
    if(m){
        // (1+q^m)(1-q^(2m-1))/(1-q^(s+n)).
        a=m*L;b=(2*m-1)*L;d=(s+n)*L;
        for(int i=0;i<=top*L;i+=L){
            U c=2;
            for(int j=i;j<i+L;++j){
                W v=W(p[j])+p[j-a]+r[j-d]+(~p[j-b])+(~p[j-a-b])+c;
                r[j]=U(v);c=U(v>>64);
            }
        }
        swap(p,r);
    }
    for(int i=0;i<=top;++i){
        U* t=p+i*L;
        if(t[L-1]>>63){fprintf(stderr,"decrease %d %d %d\n",m,n,i);exit(1);}
        if(!t[0]&&all_of(t,t+L,[](U v){return v==0;})){
            if(i<=D/2)printf("tie %d %d %d\n",m,n,i);
        }else if(i>D/2){fprintf(stderr,"bad midpoint %d %d %d\n",m,n,i);exit(1);}
    }
}
void run(int jobs,int id,int end){
    int L=digits(end),pad=6*end*L,size=pad+(2+deg(0,end)/2)*L;
    vector<U> x(size),y(size),z(size);
    U *base=x.data()+pad,*p=y.data()+pad,*r=z.data()+pad;
    base[0]=1;
    for(int n=0;n<=end;++n){
        if(n)step(base,r,0,n);
        if(n%jobs!=id)continue;
        copy_n(base,digits(n)*(1+(deg(0,n)+1)/2),p);
        for(int m=1;m+n<=end;++m)step(p,r,m,n);
        printf("n %03d through m %03d\n",n,end-n);fflush(stdout);
    }
}
int main(int argc,char**argv){
    int end=argc>1?atoi(argv[1]):239;
    int jobs=argc>2?atoi(argv[2]):3;
    if(end<1||end>480||jobs<1||jobs>6)return 2;
    vector<thread> pool;
    for(int i=0;i<jobs;++i)pool.emplace_back(run,jobs,i,end);
    for(auto& t:pool)t.join();
}
