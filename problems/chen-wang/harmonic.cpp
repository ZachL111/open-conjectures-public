// Adapted from ../wz-f4/harmonic.cpp.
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
constexpr int D=1000,End=24000,H=100,B=12000;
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
                // 2 sin(pi h t)>=h t (6.28-10.4 (h t)^2), M t >= W/6.29
                Z width=628LL*B*B-1040LL*(i+1)*(i+1)*h*h;
                a[h]=Z(W(S)*629*B*B/((M>=250?64:M>=125?48LL:16LL)*h*h*width))+1;
            }else if(d){
                Z width=min(d*(628LL*B*B-1040LL*d*d),B/2*(628LL*B*B-1040LL*(B/2)*(B/2)));
                a[h]=min(Z(W(S)*100*B*B*B/(W(M)*h*width))+1,
                         Z(W(S)*629*(i+1)*B*B/(W(M>=250?64:M>=125?48:16)*h*width))+1);
            }else a[h]=10*S;
        }
        rows.push_back(std::move(a));
    }
    return rows;
}
#include "family.h"
#include <array>
constexpr int Q=100000,cut=24*Q;
using Row=array<Z,H+1>;
Row Tree[16384];
int mmin,err,goal,fail,mmax;
Z badLo,badHi;
long long nc,na;
void build(int M){
    auto raw=arcs(M);
    for(int i=0;i<8192;++i)for(int j=1;j<=H;++j)Tree[8192+i][j]=i<6000?raw[i][j]:0;
    for(int i=8191;i;--i)for(int j=1;j<=H;++j)Tree[i][j]=max(Tree[2*i][j],Tree[2*i+1][j]);
}
bool angular(int i,int begin,int end,Z L,const Row& C,const Row& cap,int tail){
    if(begin>=6000)return true;
    ++na;
    int div=mmin>=62&&begin>=5900?2:0;
    Z v=tail*S/H+(div?(L+div-1)/div:0);
    for(int j=1;j<=H;++j)if(!div||j%div)v+=min(cap[j],up(C[j],Tree[i][j]));
    if(v+goal*(S/1000)<L)return true;
    if(end-begin==1){fail=begin;badHi=v;return false;}
    int t=(begin+end)/2;
    return angular(i*2+1,t,end,L,C,cap,tail)&&angular(i*2,begin,t,L,C,cap,tail);
}
bool test(const Shape& s,const Box& box){
    ++nc;
    Z L=0, alt=-s.K*err*(S/1000);
    int a[24],b[24],d[24],k=0;
    for(auto [i,j,t,z]:s.endpoints){
        a[k]=(i*box.x[0]+j*box.x[1]+t*box.x[2])/100;b[k]=(i*box.y[0]+j*box.y[1]+t*box.y[2]+99)/100;d[k]=z;
        if(z>0)L+=max(0LL,Jl(a[k])-err*(S/1000));
        else L-=Ju(b[k]);
        alt+=z>0?Jl(a[k]):-Ju(b[k]);
        ++k;
    }
    L=max(L,alt);
    badLo=L;
    if(L<=goal*(S/1000))return false;
    int first=box.x[0]/100;
    Row C,cap;
    for(int j=1;j<=H;++j){
        Z c=s.K*S,v=c;
        for(int i=0;i<k;++i){
            Z e=hi[min(End,j*a[i])];
            c+=e;
            v+=d[i]<0?e:-(j*b[i]<=End?lo[j*b[i]]:0);
        }
        v+=6*hi[min(End,j*first)];
        C[j]=c;cap[j]=min(4*S,v)/(j*j)+1;
        if(mmax)cap[j]=cap[j]*(2*mmax)/(2*mmax+j)+1;
    }
    return angular(1,0,8192,L,C,cap,4);
}
bool cell(const Shape& s,const Box& box,int u0,int u1){
    if(box.invalid()||s.K*box.x[0]>u1||s.K*box.y[0]<u0)return true;
    if(mmax&&(s.K*box.y[0]<(s.K*s.L*Q)/mmax||box.x[1]>0&&box.y[1]<Q/mmax||box.x[2]>0&&box.y[2]<Q/mmax))return true;
    if(test(s,box))return true;
    Box a=box,b=box;
    if(!box.split(a,b)){
        printf("fail k%d x%d y%d z%d L%lld U%lld arc%d\n",s.K,box.x[0],box.x[1],box.x[2],badLo,badHi,fail);
        return false;
    }
    return cell(s,a,u0,u1)&&cell(s,b,u0,u1);
}
int main(){
    tables();read_shapes();bool ok=true;
    for(auto row:vector<vector<int>>{{1,3600,500,9,121,0},{1,3600,250,16,121,500},{1,3600,125,28,150,250},{1,3600,62,51,250,125},
        {1,3600,32,87,450,62},{1,3600,25,107,545,32},{1,3600,22,119,600,25},{1,3600,18,140,705,22},{1,3600,15,165,850,18},{1,3600,12,195,1000,15}}){
        mmax=row[5];
        mmin=row[2];err=row[3];goal=row[4];nc=na=0;build(mmin);
        for(auto& s:shapes){

            int w=min(cut,(row[1]*Q+s.K-1)/s.K);

            if(!cell(s,Box(w),row[0]*Q,row[1]*Q))ok=false;
        }
        printf("u%d..%d M%d goal%d boxes%lld angles%lld\n",row[0],row[1],mmin,goal,nc,na);fflush(stdout);
    }
    return !ok;
}
