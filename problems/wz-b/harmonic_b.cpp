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
Z upper(const vector<vector<Z>>& arc,int b,int g,int u,int top){
    Z C[H+1],cap[H+1];
    for(int h=1;h<=H;++h){
        Z x=hi[min(End,h*b)],y=hi[min(End,h*g)],z=hi[min(End,h*u)];
        C[h]=S+x+y+up(y,y)+z+up(z,z);
        Z lower=h*top>End?0:lo[h*top];
        cap[h]=(S+min(S/4,up(y,S-lower)))/(h*h)+1;
    }
    Z best=0;
    for(auto& a:arc){
        Z total=5*S/(4*H)+1;
        for(int h=1;h<=H;++h)total+=min(cap[h],up(C[h],a[h]));
        best=max(best,total);
    }
    return best;
}
void bounds(int M,int umin,int bmin,int err,int goal,bool sector){
    auto arc=arcs(M);
    Z least=100*S;
    int bb=0,gg=0;
    // beta and gamma are in thousandths.
    for(int b=bmin;b<=1000;b+=50){
        int top=b+50;
        if(sector&&b==1000)break;
        for(int g=0;g<=(sector?1000:3000);g+=50){
            if(g+50+top<umin&&b<1000&&g<3000)continue;
            if(sector&&(g+b>1000||g+50+top<1000))continue;
            Z harm=upper(arc,b,g,max(umin,b+g),g==3000?End+1:g+50);
            for(int x=b;x<(b==1000?1001:top);x+=2){
                for(int y=g;y<(g==3000?3001:g+50);y+=2){
                    if(x+4+y<umin&&b<1000&&g<3000)continue;
                    if(sector&&(x+y>1000||x+y+4<1000))continue;
                    int upY=y==3000?End:y+2;
                    int u=max(umin,x+y);
                    // H(u)=J(2u)-J(u) is decreasing past 1.
                    Z L=Jl(x)+Jl(2*y)-Ju(upY)+Jl(u)-Ju(2*u);
                    Z diff=L-harm-err*(S/1000);
                    if(sector){
                        // V_0/(2m) <= beta*(7-7 beta+2 beta^2+.005)/24.
                        diff-=Z((W(S)*(x+2)*(7005000-7000*x+2*x*x)+23999999999LL)/24000000000LL);
                        diff-=goal*(S/1000);
                    }else diff-=goal*min(1000,x+2)*(S/1000000);
                    if(diff<least)least=diff,bb=x,gg=y;
                }
            }
        }
    }
    printf("M%d goal%d sector%d min%lld b%d g%d\n",M,goal,sector,least,bb,gg);
    fflush(stdout);
    if(least<=0)exit(1);
}
int main(){
    tables();
    bounds(600,1000,250,9,78,true);
    bounds(300,1000,250,16,300,false);
    bounds(150,2000,250,29,380,false);
    bounds(100,4000,300,41,380,false);
    bounds(50,6000,500,74,380,false);
    bounds(40,12000,1000,90,380,false);
}
