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
#include "family.h"
#include <functional>
constexpr int Q=100000,CUT=16*Q;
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
ZI F2[N+1],G2[N+1];
ZI F(ZI* arr,int t,bool upper){
    int i=t/100,r=t%100;
    if(i>=N)return arr[N];
    return arr[i]+((arr[i+1]-arr[i])*r+99*int(upper))/100;
}
ZI envelope(const Shape& s,int x,int y,int w,int h,bool upper){
    pair<int,int> a[7];
    int k=0;
    for(auto [r,t,d]:s.endpoints){
        bool hi=(d>0)==upper;
        a[k++]={min(CUT,r*(hi?w:x)+t*(hi?h:y)),d};
    }
    sort(a,a+k,greater<pair<int,int>>());
    int prev=CUT,c=0;
    ZI E=upper?4*Z*S/10000:-Z*S/4000000;
    for(int j=0;j<=k;++j){
        int e=j==k?0:a[j].first;
        int d=max(-1,min(c,4));
        if(d){
            ZI* tab=upper?(d>0?G2:F2):(d>0?P:R);
            bool round=(d>0)==upper;
            E+=d*(F(tab,prev,round)-F(tab,e,!round));
        }
        prev=e;
        if(j<k)c+=a[j].second;
    }
    return E;
}
int row,pa,pb,pg;
char kind;
ZI checks,rlo,rhi;
bool cell(const Shape& s,int x,int y,int w,int h,int u0,int u1,int g){
    if(s.kind!='B'&&w<y)return true;
    if(s.u(x,y)>u1||s.u(w,h)<u0)return true;
    int u=min(u1,s.u(w,h)),a=max(u0,s.u(x,y));
    ZI d=max(ZI(s.K)*s.L*Q,16LL*u),m=max(ZI(s.K)*s.L*Q,16LL*a);
    ZI lowloss=envelope(s,x,y,w,h,false);
    ZI lower=ZI(Wide(lowloss)*d/(Wide(Z)*S*u/100));
    ++checks;
    ZI upper=0;
    if(u0==u1){
        if(lower>=g)return true;
    }else{
        if(lower>=g+350)return true;
        if(lower>=g+50){
            ZI f=u>=CUT?0:flow[(u+99)/100];
            upper=ZI(Wide(envelope(s,x,y,w,h,true))*m*100/(Wide(Z)*S*a)+1)
                +(100*(S-f)+S-1)/S;
            int i=min(5,int((lower-g)/50)-1);
            constexpr ZI target[]={271,738,2008,5459,14841,40342};
            if(upper<=target[i])return true;
        }
    }
    if(w-x<=1&&h-y<=1){
        row=s.id;kind=s.kind;pa=x;pb=y;pg=g;rlo=lower;rhi=upper;
        return false;
    }
    if((w-x)>=(h-y)*(s.kind=='B'?s.K-1:1)&&w-x>1||h-y<=1){
        int r=(x+w)/2;
        return cell(s,x,y,r,h,u0,u1,g)&&cell(s,r,y,w,h,u0,u1,g);
    }
    int r=(y+h)/2;
    return cell(s,x,y,w,r,u0,u1,g)&&cell(s,x,r,w,h,u0,u1,g);
}
bool test_band(int w,int v,int u0,int g,bool sector){
    profile(w,v,0);
    int begin=u0;
    for(int end:{1,2,4,6,8,12,16,24,32,48,64,2400}){
        if(begin>=end&&!sector)continue;
        build(min(w>=16*W?8:63,2*end));
        for(auto& s:shapes){
            int a=min(CUT,(end*Q+s.K-1)/s.K);
            int b=s.kind=='B'?min(CUT,(end*Q+s.K*(s.K-1)-1)/(s.K*(s.K-1))):a;
            int goal=sector?g+int((s.K*s.L*14+9)/10):g;
            if(!cell(s,0,0,a,b,begin*Q,end*Q,goal))return false;
        }
        if(sector)break;
        begin=end;
    }
    return true;
}
int split(int w,int v,int u0,int g,bool sector){
    if(test_band(w,v,u0,g,sector))return 1;
    if(v-w<=1){
        printf("fail w%d g%d row%d%c x%d y%d lower%lld upper%lld\n",w,pg,row,kind,pa,pb,rlo,rhi);
        return -1;
    }
    int t=(w+v)/2,x=split(w,t,u0,g,sector);
    if(x<0)return x;
    int y=split(t,v,u0,g,sector);
    return y<0?y:x+y;
}
int main(){
    tables();read_shapes();
    for(int i=0;i<N;++i){
        F2[i+1]=F2[i]+flow[i+1];
        G2[i+1]=G2[i]+fhigh[i];
    }
    bool ok=true;
    for(auto row:vector<vector<int>>{{40,45,6,80},{45,50,6,150},{50,60,4,185},
        {60,75,4,300},{75,85,2,220},{85,100,2,290},{100,150,2,445},
        {150,175,1,300},{175,200,1,400},{200,250,1,550},{250,300,1,800},
        {300,500,1,1000},{500,1600,1,1060},{500,1600,1,3000,1},
        {1600,2400,1,1100},{2400,3200,1,1100},{3200,4800,1,1100},{1600,4800,1,3000,1}}){
        checks=0;
        int x=split(row[0]*1000,row[1]*1000,row[2],row[3],row.size()>4);
        printf("band %d..%d u%d g%d cells%d checks%lld\n",row[0],row[1],row[2],row[3],x,checks);
        if(x<0)ok=false;
        fflush(stdout);
    }
    return !ok;
}
