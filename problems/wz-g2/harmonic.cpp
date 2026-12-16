// Reuse of ../wz-dixon/harmonic.cpp through arcs(). G2 lower and upper bounds below.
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
int countBoxes;
bool positive(int a,int A,int b,int C,int u,Z goal){
    if(A+C<u)return true;
    Z res=Jl(a)+2*Jl(b)+Jl(a+b)+Jl(a+2*b)+Jl(2*a+3*b)
          -Ju(2*A)-Ju(2*C)-Ju(3*C)-Ju(3*(A+C));
    if(res>=goal){++countBoxes;return true;}
    if(A-a>=C-b&&A-a>1){
        int m=(a+A)/2;
        return positive(a,m,b,C,u,goal)&&positive(m,A,b,C,u,goal);
    }
    if(C-b>1){
        int m=(b+C)/2;
        return positive(a,A,b,m,u,goal)&&positive(a,A,m,C,u,goal);
    }
    printf("fail box %d %d %d %d lower %lld\n",a,A,b,C,res);
    return false;
}
bool check(int M,int u,int base,int err,int goal){
    countBoxes=0;
    bool ok=positive(0,End,0,End,u,base*(S/1000));
    auto t=arcs(M);
    Z cost=0;
    int idx=0,at=0;
    for(auto& row:t){
        Z val=2*S/H;
        for(int h=1;h<=H;++h){
            Z a=hi[min(End,h*u/2)],b=hi[min(End,h*u)],c=hi[min(End,2*h*u)],d=hi[min(End,3*h*u)];
            val+=min(2*S/(h*h)+1,up(6*S+a+3*b+c+d,row[h]));
        }
        if(val>cost){cost=val;at=idx;}
        ++idx;
    }
    Z lower=(base-err)*(S/1000)-cost;
    printf("u%d M%d boxes%d cost%lld cell%d lower%lld goal%d\n",u,M,countBoxes,cost,at,lower,goal);
    return ok&&lower>=goal*(S/1000);
}
int main(){
    tables();
    bool ok=true;
    ok&=check(240,1000,1380,32,455);
    ok&=check(120,1000,1380,58,250);
    ok&=check(60,2000,2000,104,400);
    ok&=check(25,4000,2350,213,700);
    return !ok;
}
