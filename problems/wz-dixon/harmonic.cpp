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
                // 2 sin(pi h t)>=h t (6.28-10.4 (h t)^2), M t >=16/6.29
                Z width=628LL*B*B-1040LL*(i+1)*(i+1)*h*h;
                a[h]=Z(W(S)*629*B*B/(16LL*h*h*width))+1;
            }else if(d){
                Z width=min(d*(628LL*B*B-1040LL*d*d),B/2*(628LL*B*B-1040LL*(B/2)*(B/2)));
                a[h]=min(Z(W(S)*100*B*B*B/(W(M)*h*width))+1,
                         Z(W(S)*629*(i+1)*B*B/(W(16)*h*width))+1);
            }else a[h]=10*S;
        }
        rows.push_back(std::move(a));
    }
    return rows;
}
bool test(int M,int u,int err,int goal){
    Z l=2*Jl(u)-Ju(2*u)-err*(S/1000);
    auto t=arcs(M);
    Z hiLoss=0;
    for(auto& row:t){
        Z val=S/H;
        for(int h=1;h<=H;++h){
            Z x=hi[min(End,u*h)],y=hi[min(End,2*u*h)];
            val+=min(S/(h*h)+1,up(S+4*x+y,row[h]));
        }
        hiLoss=max(hiLoss,val);
    }
    printf("M%d u%d real%lld cost%lld lower%lld goal%d\n",M,u,l,hiLoss,l-hiLoss,goal);
    return l-hiLoss>goal*(S/1000);
}
int main(){
    tables();
    bool ok=true;
    ok&=test(307,650,13,184);
    ok&=test(200,650,19,120);
    ok&=test(200,1000,19,478);
    ok&=test(100,1000,34,250);
    ok&=test(50,2000,61,400);
    ok&=test(25,4000,107,700);
    return !ok;
}
