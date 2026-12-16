// Adapted from ../super-narayana/unimodality/c2/large/compact.cpp for w through 64.
// Requires C++17 with signed 128-bit integers. Compile with -ftrapv.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <deque>
using namespace std;
using ZI=long long;
using Wide=__int128;
constexpr int Z=1000,W=100000,Y=16,N=Z*Y,T=100000,L=100000;
constexpr ZI S=10000000000LL,eps=2000;
ZI sine[3*T+2],hyper[N+1],flow[N+1],fhigh[N+1],logs[64*L+2];
ZI low[N],high[N],bound[N+1],sumq[N+1];
ZI series(int x,int y,bool trig){
    ZI value=S,total=S;
    for(int i=1;i<=32;++i){
        value=ZI(Wide(value)*x*x/(Wide(y)*y*(2*i)*(2*i+1)));
        total+=(trig&&i%2?-value:value);
    }
    return total;
}
ZI atan2h(ZI x,ZI y){
    ZI p,v;
    p=ZI(Wide(S)*x/y);v=p;
    for(int i=1;i<=18;++i){
        p=ZI(Wide(p)*x/y*x/y);
        v+=p/(2*i+1);
    }
    return 2*v;
}
void tables(){
    for(int i=0;i<=3*T;++i)sine[i]=series(i,T,true);
    for(int i=0;i<=N;++i){
        hyper[i]=series(i,2*Z,false);
        flow[i]=ZI(Wide(S)*S/(hyper[i]+eps)*S/(hyper[i]+eps));
        fhigh[i]=ZI(Wide(S)*S/(hyper[i]-eps)*S/(hyper[i]-eps))+2;
    }
    ZI log2=atan2h(1,3);
    for(int i=0;i<=64*L+1;++i){
        ZI b=ZI(L)*L,a=b+ZI(i)*i;
        int k=0;
        while(a>=2*b)b*=2,++k;
        logs[i]=(k*log2+atan2h(a-b,a+b))/2;
    }
}
void profile(int w,int v,int c){
    ZI minw=min(W,w),maxw=min(W,v);
    for(int i=0;i<N;++i){
        ZI a=ZI(w)*i*T/(2LL*W*Z),b=(ZI(v)*(i+1)*T+2LL*W*Z-1)/(2LL*W*Z);
        int p,r;
        if(b<=3*T){
            p=int(Wide(w)*(sine[b]-eps)*L/(ZI(W)*(hyper[i+1]+eps)));
            r=int(Wide(v)*(sine[a]+eps)*L/(ZI(W)*(hyper[i]-eps)))+1;
        }else{
            ZI m=(a+b)/2,pi=314159,h=(m+pi/2)/pi,d=abs(m-h*pi);
            ZI sn=sine[d]*d/T,delta=(b-m+h)*S/T+eps;
            p=int(Wide(max(0LL,sn-delta))*2*Z*L/((i+1)*(hyper[i+1]+eps)));
            r=int(Wide(sn+delta)*2*Z*L/(i*(hyper[i]-eps)))+1;
        }
        p=max(0,min(64*L,p));r=min(64*L,r);
        low[i]=logs[p]-eps-ZI(Wide(c)*maxw*maxw*fhigh[i]/(Wide(1000)*W*W))-1;
        high[i]=logs[r]+eps-ZI(Wide(c)*minw*minw*flow[i+1]/(Wide(1000)*W*W));
    }
    bound[N]=S/4000000;
    for(int i=N-1;i>=0;--i)bound[i]=max(bound[i+1],high[i]);
}
#include "profiles.h"
// All primitive values divided by Z*S. Arguments in 10^-6.
ZI P[N+1],R[N+1];
void build(int rad){
    deque<int> l,h;
    for(int i=N-1;i>=0;--i){
        while(!l.empty()&&low[l.back()]>=low[i])l.pop_back();
        while(!h.empty()&&high[h.back()]<=high[i])h.pop_back();
        l.push_back(i);h.push_back(i);
        if(l.front()>i+rad)l.pop_front();
        if(h.front()>i+rad)h.pop_front();
        P[i+1]=i+rad>=N?0:max(0LL,low[l.front()]);
        R[i+1]=i+rad>=N?max(S/4000000,high[h.front()]):high[h.front()];
    }
    for(int i=0;i<N;++i){P[i+1]+=P[i];R[i+1]+=R[i];}
}
ZI F(ZI* arr,int t,bool upper){
    if(t>=1000*N)return arr[N]+(upper?Z*S/4000000:0);
    int i=t/1000,r=t%1000;
    return arr[i]+((arr[i+1]-arr[i])*r+999*int(upper))/1000;
}
int wi,wa,wb,wg,wr;
bool check(const Shape& s,int a,int b,int g,int minM,int umax,int sector){
    ZI L=0;
    for(int j=1;j<=s.A;++j){
        int c=s.c[j];
        if(c>0)L+=c*(F(P,j*a,false)-F(P,(j-1)*b,true));
        if(c<0)L+=c*(F(R,j*b,true)-F(R,(j-1)*a,false));
    }
    if(sector){
        if(L>=Z*S*g/1000)return true;
    } else {
        int u=min(umax,b*s.A);
        if(Wide(L)*max(1400000000LL,35LL*u)>=Wide(g)*Z*S*u/100)return true;
    }
    if(b-a<=1){wi=s.id;wa=a;wb=b;wg=g;wr=minM;return false;}
    int m=(a+b)/2;
    return check(s,a,m,g,minM,umax,sector)&&check(s,m,b,g,minM,umax,sector);
}
bool test_band(int w,int v,int u0,int g,int sector){
    profile(w,v,0);
    if(sector){
        build(1);
        for(auto& s:shapes)if(!check(s,1000000/s.A,(1000000+s.A-1)/s.A,g,1400,1000000,1))return false;
        return true;
    }
    int begin=1000000*u0;
    for(int end:{1400000,2800000,5600000,11200000,22400000,40600000,500000000}){
        if(begin>=end)continue;
        build(min(29,(end+1399999)/1400000));
        for(auto& s:shapes){
            int a=begin/s.A,b=(end+s.A-1)/s.A;
            if(!check(s,a,b,g,0,end,0))return false;
        }
        begin=end;
    }
    return true;
}
int split(int w,int v,int u0,int g,int sector){
    if(test_band(w,v,u0,g,sector))return 1;
    if(v-w<=1){
        printf("fail w%d g%d row%d a%d b%d sector%d\n",w,g,wi,wa,wb,sector);
        return -1;
    }
    int t=(w+v)/2,x=split(w,t,u0,g,sector);
    if(x<0)return x;
    int y=split(t,v,u0,g,sector);
    return y<0?y:x+y;
}
int main(){
    tables();read_shapes();
    bool ok=true;
    for(auto row:vector<vector<int>>{{42,50,4,310},{50,75,4,440},{75,100,2,550},
        {100,150,2,720},{150,200,1,680},{200,300,1,980},{300,500,1,1400},
        {500,6400,1,1600},{500,6400,1,50,1}}){
        int x=split(row[0]*1000,row[1]*1000,row[2],row[3],row.size()>4);
        printf("band %d..%d u%d g%d cells%d\n",row[0],row[1],row[2],row[3],x);
        if(x<0)ok=false;
        fflush(stdout);
    }
    return !ok;
}
