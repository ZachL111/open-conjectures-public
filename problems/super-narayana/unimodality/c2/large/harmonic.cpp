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
Z harmonic(const vector<vector<Z>>& arc,int type,int b,int u,int top){
    Z C[H+1],cap[H+1];
    for(int h=1;h<=H;++h){
        Z x=hi[min(End,h*b)],y=hi[min(End,h*u)];
        C[h]=type==2?4*S+2*(x+y+up(x,y)):up(S+x,S+y);
        cap[h]=type*S/(h*h)+1;
        if(type==1){
            Z z=h*top>End?0:lo[h*top];
            cap[h]=min(cap[h],up(S-z,S+y)/(h*h)+1);
        }
    }
    Z best=0;
    for(auto& a:arc){
        Z total=type*S/H+1;
        for(int h=1;h<=H;++h)total+=min(cap[h],up(C[h],a[h]));
        best=max(best,total);
    }
    return best;
}
// err = upper bound for (1.08 + 0.5 log M)/M in thousandths.
void full(int M,int u,int bmin,int err,int goal,bool sector){
    auto arc=arcs(M);
    Z harm=harmonic(arc,2,bmin,u,0),least=100*S;
    int bb=0,gg=0;
    for(int b=bmin;b<=1000;b+=2)for(int g=0;g<=(sector?1000:8000);g+=2){
        int j=(g==8000?End:g+2);
        Z L=Jl(b)+Jl(u)-Ju(b+u)+Jl(g)-Ju(2*j)+Jl(b+g)+Jl(u+g)-Ju(b+u+j);
        Z diff=L-harm-2*err*(S/1000)-goal*min(1000,b+2)*(S/1000000);
        if(sector){
            // beta= k/l and gamma=m/l; use 1/l <= .008.
            diff-=Z((W(S)*(b+2)*(1008+b+2+j)+11999999)/12000000);
            diff-=Z((W(S)*j*j*(2*j+8)+23999999999LL)/24000000000LL);
        }
        if(diff<least)least=diff,bb=b,gg=g;
    }
    printf("full M=%d u=%d bmin=%d sector=%d goal=%d arc=%lld slack=%lld b=%d g=%d\n",
           M,u,bmin,sector,goal,harm,least,bb,gg);
    if(least<=0)exit(1);
}
void single(int M,int err,int goal){
    auto arc=arcs(M);
    Z least=100*S;
    int bb=0;
    for(int b=160;b<826;b+=2){
        int u=992-(b+2)/2;
        Z harm=harmonic(arc,1,b,u,b+2);
        Z L=Jl(b)+Jl(u)-Ju(b+u);
        Z diff=L-harm-err*(S/1000)-goal*min(413,b+2)*(S/1000000);
        if(diff<least)least=diff,bb=b;
    }
    printf("single M=%d goal=%d slack=%lld b=%d\n",M,goal,least,bb);
    if(least<=0)exit(1);
}
int main(){
    tables();
    full(130,1000,400,28,420,true);
    full(100,1000,400,34,350,false);
    full(65,1300,400,49,350,false);
    full(32,2000,400,88,350,false);
    full(31,4000,400,91,350,false);
    full(13,4000,1000,182,560,false);
    single(130,28,590);
    single(77,43,400);
}
