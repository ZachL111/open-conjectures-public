// Modular first differences adapting the signed sweep of ../wz-sporadic/.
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

struct Case {
    int id,K=1,limit;
    char kind;
    vector<int> part;
    Polynomial build(int s,int t)const{
        int m=kind=='D'?t:s,n=kind=='D'?s:t,N=limit*K;
        Polynomial p(N);
        auto add=[&p](int x,int e){for(int i=1;i<=x;++i)p.v[i]+=e;};
        for(int r:part)add(r*m,1);
        add(K*m,-1);
        if(kind=='B'){
            add(m-(K-1)*n,1);add(K*n,1);add(n,-1);
        }else{
            add(m+(K-1)*n,1);add(n,1);add(K*n,-1);
        }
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
        bool dip=false;
        for(int i=0;i<=top;++i)if(p[i*L+L-1]>>63)dip=true;
        if(dip){
            for(int i=1;i<=top;++i){
                U carry=0,z=0;
                for(int j=0;j<L;++j){
                    W v=W(p[i*L+j])+p[(i-1)*L+j]+carry;
                    z=U(v);carry=U(v>>64);
                }
                if(z>>63){fprintf(stderr,"failure id%d %c\n",id,kind);exit(1);}
            }
        }
        return dip;
    }
    void run()const{
        int N=K*limit,cap=(3+5*N+64)/64;
        int pad=N*cap,size=pad+(3+N*N/4)*cap;
        vector<U> x(size),y(size),z(size);
        U* p=x.data()+pad,*r=y.data()+pad,*s=z.data()+pad;
        p[0]=1;
        int count=0;
        Polynomial base(N);
        for(int l=1;l<limit;++l){
            auto prev=build(l,0);
            if(step(p,r,base,prev))abort();
            base=prev;
            copy_n(p,((base.D+1)/2+1)*base.L,r);
            int last=kind=='B'?l/(K-1):kind=='C'?l:l-1;
            for(int t=1;t<=last;++t){
                auto cur=build(l,t);
                if(step(r,s,prev,cur))printf("%02d %c dip %d %d\n",id,kind,l,t);
                ++count;prev=std::move(cur);
            }
        }
        printf("%02d %c checked %d\n",id,kind,count);fflush(stdout);
    }
};

int main(int argc,char**argv){
    int jobs=argc>1?atoi(argv[1]):3;
    if(jobs<1||jobs>6)return 2;
    vector<Case> cases(51);
    for(auto& c:cases){
        int n;
        if(scanf("%d %c%d%d",&c.id,&c.kind,&c.limit,&n)!=4)return 3;
        c.part.resize(n);
        for(int& r:c.part){if(scanf("%d",&r)!=1)return 4;c.K+=r;}
        if(c.K*c.limit>1000)return 5;
    }
    vector<thread> pool;
    // Spread the large D instances across workers.
    for(int i=0;i<jobs;++i)pool.emplace_back([&,i]{
        for(size_t j=0;j<cases.size();++j)if((j+j/3)%jobs==size_t(i))cases[j].run();
    });
    for(auto& t:pool)t.join();
}
