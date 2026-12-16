// Signed modular recurrence for the first differences of dilated
// Bober sporadics, adapted from ../wz-b/finite.cpp.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <thread>
#include <vector>
using namespace std;
using U=uint64_t;
using W=unsigned __int128;

struct Case {
    int id,A,degree,num,colors;
    vector<int>a,b;
    int limbs(int n) const {
        // 1+n*num+4 sqrt(colors*degree*n^2/2) bits for absolute values.
        int l=1;
        while(64*l<=3+n*num||(64*l-3-n*num)*(64*l-3-n*num)<=8*colors*degree*n*n)++l;
        return l;
    }
    void run(int limit) const {
        int last=(limit-1)/A, pad=2*limit, cap=limbs(last);
        vector<U> x((pad+2+degree*last*last/2)*cap),y(x.size());
        U* p=x.data()+pad*cap;
        U* r=y.data()+pad*cap;
        *p=1;
        int prev=1;
        for(int n=1;n<=last;++n){
            int old=degree*(n-1)*(n-1)+1,top=(degree*n*n+1)/2;
            int l=limbs(n);
            if(l>prev){
                for(int i=old/2;i>=0;--i){
                    U sign=U(0)-(p[i*prev+prev-1]>>63);
                    for(int j=l-1;j>=prev;--j)p[i*l+j]=sign;
                    for(int j=prev-1;j>=0;--j)p[i*l+j]=p[i*prev+j];
                }
                prev=l;
            }
            for(int i=old/2+1;i<=top;++i){
                U carry=1;
                for(int j=0;j<l;++j){
                    W v=(i>old)?0:W(~p[(old-i)*l+j])+carry;
                    p[i*l+j]=U(v); carry=U(v>>64);
                }
            }
            vector<int> v(A*n+1),u,d;
            for(int j:a)for(int t=(n-1)*j+1;t<=n*j;++t)++v[t];
            for(int j:b)for(int t=(n-1)*j+1;t<=n*j;++t)--v[t];
            for(int t=1;t<=A*n;++t){
                if(v[t]>0)u.insert(u.end(),v[t],t*l);
                if(v[t]<0)d.insert(d.end(),-v[t],t*l);
            }
            if(u.size()!=d.size())abort();
            if(u.size()%2){u.push_back(l);d.push_back(l);}
            for(size_t h=0;h<u.size();h+=2){
                int aa=u[h],bb=u[h+1],cc=d[h],dd=d[h+1];
                for(int i=0;i<=top*l;i+=l){
                    U carry=3;
                    for(int j=i;j<i+l;++j){
                        W t=W(p[j])+p[j-aa-bb]+r[j-cc]+r[j-dd]+(~p[j-aa])+(~p[j-bb])
                            +(~r[j-cc-dd])+carry;
                        r[j]=U(t);carry=U(t>>64);
                    }
                }
                swap(r,p);
            }
            int bad=0;
            for(int i=0;i<=top;++i){
                if(p[i*l+l-1]>>63)++bad;
                if(n>=2&&i>=1&&2*i<=degree*n*n){
                    bool zero=all_of(p+i*l,p+(i+1)*l,[](U z){return z==0;});
                    if(i==1&&!zero)abort();
                    if(i>1&&zero)printf("row %02d n=%d tie %d\n",id,n,i);
                }
                if(n==1&&i>0){
                    U carry=0,word=0;
                    for(int j=0;j<l;++j){
                        W v=W(p[i*l+j])+p[(i-1)*l+j]+carry;
                        word=U(v);carry=U(v>>64);
                    }
                    if(word>>63)abort();
                }
            }
            if(n==1)printf("row %02d n=1 dips %d\n",id,bad);
            if(n>=2&&bad){fprintf(stderr,"row %d n %d dips %d\n",id,n,bad);exit(1);}
        }
        printf("row %02d checked through %d\n",id,last);fflush(stdout);
    }
};
int main(int argc,char**argv){
    int limit=argc>1?atoi(argv[1]):1400;
    int jobs=argc>2?atoi(argv[2]):3;
    if(limit<61||limit>1400||jobs<1||jobs>6)return 2;
    vector<Case> cases(52);
    for(auto& c:cases){
        int m; cin>>c.id>>c.A>>c.degree>>c.num>>c.colors>>m;
        c.a.resize(m);c.b.resize(m+1);
        for(auto& t:c.a)cin>>t;
        for(auto& t:c.b)cin>>t;
        if(!cin)return 3;
    }
    vector<thread> pool;
    for(int id=0;id<jobs;++id)pool.emplace_back([&,id]{
        for(int i=id;i<52;i+=jobs)cases[i].run(limit);
    });
    for(auto& t:pool)t.join();
}
