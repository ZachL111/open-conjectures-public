// Modular first differences adapting the signed sweep of ../wz-f4/.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <thread>
#include <vector>
using namespace std;
using U=uint64_t;
using W=unsigned __int128;

struct Polynomial{
    int D=0,L=1;
    vector<int> v;
    Polynomial(int N):v(N+1){}
};

#include "family.h"
struct Case {
    int K,limit;
    Polynomial build(int a,int b,int c0)const{
        int N=limit*K;
        Polynomial p(N);
        for(auto [x,y,z,e]:shapes[K-3].endpoints)
            for(int i=1;i<=x*a+y*b+z*c0;++i)p.v[i]+=e;
        int R=0,c=0,C=0;
        for(int j=1;j<=N;++j){
            p.D-=j*p.v[j];R+=max(0,-p.v[j]);c=max(c,p.v[j]);C+=p.v[j];
        }
        if(p.D<0||p.D>N*N||R>3*N||c>4||C!=0)abort();
        while(64*p.L<=3+R||(64*p.L-3-R)*(64*p.L-3-R)<=8*c*p.D)++p.L;
        return p;
    }
    bool step(U*&p,U*&r,const Polynomial& old,const Polynomial& cur)const{
        int N=K*limit,prev=old.L,L=cur.L,d=old.D+1,top=(cur.D+1)/2;
        if(prev<L){
            for(int i=min(top,d/2);i>=0;--i){
                U sign=U(0)-(p[i*prev+prev-1]>>63);
                for(int j=L-1;j>=prev;--j)p[i*L+j]=sign;
                for(int j=prev-1;j>=0;--j)p[i*L+j]=p[i*prev+j];
            }
        }
        if(prev>L){
            for(int i=0;i<=min(top,d/2);++i)
                for(int j=0;j<L;++j)p[i*L+j]=p[i*prev+j];
        }
        for(int i=d/2+1;i<=top;++i){
            U carry=1;
            for(int j=0;j<L;++j){
                W v=i>d?0:W(~p[(d-i)*L+j])+carry;
                p[i*L+j]=U(v);carry=U(v>>64);
            }
        }
        vector<int> a,b;
        for(int j=1;j<=N;++j){
            int diff=cur.v[j]-old.v[j];
            if(diff>0)b.insert(b.end(),diff,j*L);
            if(diff<0)a.insert(a.end(),-diff,j*L);
        }
        if(a.size()!=b.size())abort();
        for(size_t x=0;x<a.size();++x){
            int ma=a[x],mb=b[x];
            for(int i=0;i<=top*L;i+=L){
                U carry=1;
                for(int j=i;j<i+L;++j){
                    W v=W(p[j])+r[j-mb]+(~p[j-ma])+carry;
                    r[j]=U(v);carry=U(v>>64);
                }
            }
            swap(p,r);
        }
        for(int i=1;i<=cur.D/2;++i){
            if(p[i*L+L-1]>>63)return false;
            U bits=0;
            for(int j=0;j<L;++j)bits|=p[i*L+j];
            if(!bits)return false;
        }
        return true;
    }
    void run(int id,int jobs)const{
        int N=K*limit,cap=(3+9*N+64)/64;
        int pad=N*cap,size=pad+(3+N*N/2)*cap;
        vector<U> x(size),y(size),z(size),w(size);
        U* p=x.data()+pad,*q=y.data()+pad,*r=z.data()+pad,*s=w.data()+pad;
        p[0]=1;
        Polynomial base(N);
        for(int a=1;a<limit;++a){
            auto prev=build(a,0,0);
            if(!step(p,q,base,prev))abort();
            base=prev;
            if((a-1)%jobs!=id)continue;
            int count=0;
            copy_n(p,((base.D+1)/2+1)*base.L,q);
            for(int b=0;b<=a;++b){
                if(b){
                    auto cur=build(a,b,0);
                    if(!step(q,r,prev,cur))abort();
                    prev=std::move(cur);
                }
                ++count;
                copy_n(q,((prev.D+1)/2+1)*prev.L,r);
                auto prior=prev;
                for(int c=1;c<=b;++c){
                    auto cur=build(a,b,c);
                    if(!step(r,s,prior,cur)){
                        fprintf(stderr,"non-strict k%d a%d b%d c%d\n",K,a,b,c);abort();
                    }
                    prior=std::move(cur);
                    ++count;
                }
            }
            printf("k%d a%03d strict %d\n",K,a,count);fflush(stdout);
        }
    }
};

int main(int argc,char**argv){
    int jobs=argc>1?atoi(argv[1]):2;
    if(jobs<1||jobs>4)return 2;
    read_shapes();
    for(const Shape& a:shapes){
        Case c{a.K,a.L};
        if(c.limit<1||c.K*c.limit>400)return 5;
        vector<thread> pool;
        for(int i=0;i<jobs;++i)pool.emplace_back([&,i]{c.run(i,jobs);});
        for(auto& t:pool)t.join();
    }
}
