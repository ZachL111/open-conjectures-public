// Compact-frequency bounds for Q = g_w - c f and two types of length lists.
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
ZI sine[3*T+2],hyper[N+1],flow[N+1],fhigh[N+1],logs[16*L+2];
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
    for(int i=0;i<=16*L+1;++i){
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
        p=max(0,min(16*L,p));r=min(16*L,r);
        low[i]=logs[p]-eps-ZI(Wide(c)*maxw*maxw*fhigh[i]/(Wide(1000)*W*W))-1;
        high[i]=logs[r]+eps-ZI(Wide(c)*minw*minw*flow[i+1]/(Wide(1000)*W*W));
    }
    bound[N]=S/4000000;
    for(int i=N-1;i>=0;--i)bound[i]=max(bound[i+1],high[i]);
}
struct Line{int slope; ZI intercept;
    ZI at(ZI t)const{return intercept+slope*t;}
};
struct Envelope{
    deque<Line> q;
    void push(Line z){
        while(q.size()>=2){
            Line a=q[q.size()-2],b=q.back();
            if(Wide(a.intercept-b.intercept)*(z.slope-b.slope)<
               Wide(b.intercept-z.intercept)*(b.slope-a.slope))break;
            q.pop_back();
        }
        q.push_back(z);
    }
    ZI query(ZI t){
        while(q.size()>=2&&q[0].at(t)<=q[1].at(t))q.pop_front();
        return q[0].at(t);
    }
};
bool fail(int type,int w,int v,int i,ZI deficit){
    if(v-w<=1)
        printf("fail type=%d w=%d v=%d index=%d deficit=%lld\n",type,w,v,i,deficit);
    return false;
}
bool test(int w,int v,int c,int h,int high_u){
    profile(w,v,c);
    int z0=min(Z,int(2500LL*W/v)),z1=min(3*Z,int(3000LL*W/v));
    if(low[z0]<bound[z1])return fail(0,w,v,z0,bound[z1]-low[z0]);
    int begin=z0;
    for(int endpoint:{1050,1200,1450,1750,2050,N}){
        int radius=endpoint==N?(Z+12)/13:(endpoint+30)/31;
        deque<int> q;
        sumq[0]=0;
        for(int i=0;i<N;++i){
            while(!q.empty()&&low[q.back()]>=low[i])q.pop_back();
            q.push_back(i);
            if(i>=radius){
                int b=i-radius;
                while(q.front()<b)q.pop_front();
                sumq[b+1]=sumq[b]+low[q.front()];
            }
        }
        for(int b=N-radius;b<N;++b){
            while(q.front()<b)q.pop_front();
            sumq[b+1]=sumq[b]+min(low[q.front()],-S/20000);
        }
        Envelope env;
        int j=0;
        for(int i=begin;i<endpoint;++i){
            while(2*j<=i+1){
                ZI part=max({sumq[2*j],sumq[min(N,2*j+1)],sumq[min(N,2*j+2)]})
                    -min(sumq[j],sumq[j+1]);
                env.push({j,part});
                ++j;
            }
            ZI total=min(sumq[i],sumq[i+1]);
            ZI A=(i+1)*bound[i]+env.query(-bound[i]);
            if(total<A)return fail(1,w,v,i,A-total);
            ZI B=(i+1)*bound[max(i,Z)]+min(i+1,Z)*(S/1000)*h;
            if(total<B)return fail(2,w,v,i,B-total);
            if(high_u){
                ZI D=(i+1)*bound[max(i,4*Z)]+min(i+1,Z)*(S/1000)*high_u;
                if(total<D)return fail(3,w,v,i,D-total);
            }
        }
        if(endpoint==N){
            // For b beyond 16 the negative tail and b sup Q are tiny.
            ZI tail=Z*S/1000;
            ZI A=tail+max(env.query(0),Z*S/1000);
            ZI B=tail+max(h,high_u)*Z*(S/1000);
            if(sumq[N]<max(A,B))return fail(4,w,v,N,max(A,B)-sumq[N]);
        }
        begin=endpoint;
    }
    return true;
}
int verify(int w,int v,int c,int h,int high=0){
    if(test(w,v,c,h,high))return 1;
    if(v-w<=1)exit(1);
    int mid=(w+v)/2;
    return verify(w,mid,c,h,high)+verify(mid,v,c,h,high);
}
#ifndef TABLES_ONLY
int main(){
    tables();
    for(auto row:vector<vector<int>>{
            {40,55,310,0,0},{55,70,270,0,0},{70,85,230,0,0},{85,100,190,9,0},
            {100,125,170,14,0},{125,150,180,26,0},{150,200,200,40,0},
            {200,250,200,76,0},{250,300,180,135,0},{300,400,150,210,0},
            {400,600,100,380,0},{600,1600,60,270,480}}){
        int n=verify(row[0]*1000,row[1]*1000,row[2],row[3],row[4]);
        printf("%d..%d c=%d h=%d high=%d cells=%d\n",row[0],row[1],row[2],row[3],row[4],n);
        fflush(stdout);
    }
}

#endif
