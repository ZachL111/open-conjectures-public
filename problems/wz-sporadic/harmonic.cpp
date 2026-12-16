// Integer tables and arc bounds from ../super-narayana/unimodality/c2/large/harmonic.cpp.
// Far-angle bounds using integer enclosures. Compile with -ftrapv.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using Z=long long;
using W=__int128;
constexpr Z S=1000000000000LL;
constexpr int D=1000,End=24000,H=80,B=12000;
Z lo[End+1],hi[End+1],jl[End+1],ju[End+1];
Z up(Z a,Z b){return Z((W(a)*b+S-1)/S);}
void tables(){
    lo[0]=hi[0]=S;
    for(int i=1;i<=End;++i){
        lo[i]=Z(W(lo[i-1])*999000499833/S);
        hi[i]=up(hi[i-1],999000499834);
    }
    for(int x=1;x<=End;++x){
        Z l=1644934066848LL,u=l+1;
        for(int h=1;h<=1000;++h){
            l-=hi[min(End,h*x)]/(h*h)+1;
            u-=(h*x>End?0:lo[h*x])/(h*h);
        }
        jl[x]=l-hi[min(End,1000*x)]/1000-1;
        ju[x]=u;
    }
}
Z Jl(int x){return jl[min(x,End)];}
Z Ju(int x){return x>=End?1644934066849LL:ju[x];}
// Upper bounds for reciprocal of 2 M h |sin(pi h t)| on each angle cell.
vector<vector<Z>> arcs(int M){
    vector<vector<Z>> rows;
    for(int i=0;i<B/2;++i){
        vector<Z> a(H+1);
        for(int h=1;h<=H;++h){
            int d=max(0,min((i*h)%B,(-i*h%B+B)%B)-h);
            if(i<B/(2*H)){
                // 2 sin(pi h t)>=h t (6.28-10.4 (h t)^2), M t >=64/6.29
                Z width=628LL*B*B-1040LL*(i+1)*(i+1)*h*h;
                a[h]=Z(W(S)*629*B*B/(64LL*h*h*width))+1;
            }else if(d){
                Z width=min(d*(628LL*B*B-1040LL*d*d),B/2*(628LL*B*B-1040LL*(B/2)*(B/2)));
                a[h]=min(Z(W(S)*100*B*B*B/(W(M)*h*width))+1,
                         Z(W(S)*629*(i+1)*B*B/(W(64)*h*width))+1);
            }else a[h]=10*S;
        }
        rows.push_back(std::move(a));
    }
    return rows;
}
#include "profiles.h"
Z upper(const vector<vector<Z>>& arc,int x,int y,const Shape& s,int& ix,Z half){
    Z C[H+1],cap[H+1];
    for(int h=1;h<=H;++h){
        Z a=S,b=0;
        for(int i=1;i<=s.A;++i){
            Z t=hi[min(End,h*x*i)];
            a+=abs(s.c[i+1]-s.c[i])*t;
            b+=abs(s.c[i])*(hi[min(End,h*x*(i-1))]-(h*x*i<=End?lo[h*x*i]:0));
        }
        C[h]=a;
        cap[h]=(S+2*hi[min(End,h*x)])/(h*h)+1;
        if(x<End)cap[h]=min(cap[h],Z(W(b)*y/(x*h*h))+1);
    }
    Z best=0;
    for(size_t i=0;i<arc.size();++i){
        Z total=(S+2*hi[min(End,H*x)])/H+1;
        bool odd=half&&i>=5900;
        if(odd)total+=half;
        for(int h=1;h<=H;h+=odd?2:1)total+=min(cap[h],up(C[h],arc[i][h]));
        if(total>best)best=total,ix=int(i);
    }
    return best;
}
void bounds(int M,int u,int v,int err,int goal){
    auto arc=arcs(M);
    Z least=100*S;
    int bb=0,row=0,att=0;
    for(auto& s:shapes){
        int start=u/s.A,end=(v+s.A-1)/s.A;
        Z current=100*S;int at=0,pos=0;
        for(int x=start;x<end;){
            int y=min(end,x+max(1,x/32));
            if(x>=End)y=end;
            int ix=0;
            Z L=0;
            for(int j=1;j<=s.A;++j){
                int d=s.c[j]-s.c[j+1];
                L+=d*(d>=0?Jl(j*x):Ju(j*y));
            }
            L-=err*(S/1000);
            if(L<=0)abort();
            Z harm=upper(arc,x,y,s,ix,M==700?(L+1)/2:0);
            Z diff=L-harm;
            if(diff<current)current=diff,at=x,pos=ix;
            x=y;
        }
        if(current<goal*(S/1000))printf("fail M%d row%d p%d att%d bound%lld\n",M,s.id,at,pos,current);
        if(current<least)least=current,bb=at,row=s.id,att=pos;
    }
    printf("M%d goal%d min%lld row%d p%d att%d\n",M,goal,least,row,bb,att);
    fflush(stdout);if(least<=goal*(S/1000))exit(1);
}
int main(){
    tables();
    read_shapes();
    bounds(700,1000,2000,25,55);
    bounds(350,2000,4000,40,65);
    bounds(175,4000,8000,80,130);
    bounds(87,8000,16000,130,225);
    bounds(43,16000,32000,180,380);
    bounds(35,32000,800000,160,500);
}
