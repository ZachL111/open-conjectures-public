// Modular first differences adapting the signed sweep of ../wz-partitions/.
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
    int K=6,limit;
    Polynomial build(int l,int m)const{
        int n=l-m,N=limit*K;
        Polynomial p(N);
        for(auto [x,y,e]:shapes[0].endpoints)
            for(int i=1;i<=x*m+y*n;++i)p.v[i]+=e;
        int R=0,c=0,C=0;
        for(int j=1;j<=N;++j){
            p.D-=j*p.v[j];R+=max(0,-p.v[j]);c=max(c,p.v[j]);C+=p.v[j];
        }
        if(p.D<0||p.D>N*N/2||R>N||c>4||C!=0)abort();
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
        int N=K*limit,cap=(3+5*N+64)/64;
        int pad=N*cap,size=pad+(3+N*N/4)*cap;
        vector<U> x(size),y(size),z(size);
        U* p=x.data()+pad,*r=y.data()+pad,*s=z.data()+pad;
        p[0]=1;
        Polynomial base(N);
        for(int l=1;l<limit;++l){
            auto prev=build(l,0);
            if(!step(p,r,base,prev))abort();
            base=prev;
            if((l-1)%jobs!=id)continue;
            copy_n(p,((base.D+1)/2+1)*base.L,r);
            for(int t=1;t<=l;++t){
                auto cur=build(l,t);
                if(!step(r,s,prev,cur)){fprintf(stderr,"non-strict m%d n%d\n",t,l-t);abort();}
                prev=std::move(cur);
            }
            printf("L%03d strict %d\n",l,l+1);fflush(stdout);
        }
    }
};

int main(int argc,char**argv){
    int jobs=argc>1?atoi(argv[1]):2;
    if(jobs<1||jobs>4)return 2;
    read_shapes();
    Case c{6,shapes[0].L};
    if(c.limit<1||c.limit>150)return 5;
    vector<thread> pool;
    for(int i=0;i<jobs;++i)pool.emplace_back([&,i]{c.run(i,jobs);});
    for(auto& t:pool)t.join();
}
