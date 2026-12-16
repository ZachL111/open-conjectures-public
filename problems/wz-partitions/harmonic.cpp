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
                // 2 sin(pi h t)>=h t (6.28-10.4 (h t)^2), M t >=16/6.29 or 48/6.29
                Z width=628LL*B*B-1040LL*(i+1)*(i+1)*h*h;
                a[h]=Z(W(S)*629*B*B/((M>=125?48LL:16LL)*h*h*width))+1;
            }else if(d){
                Z width=min(d*(628LL*B*B-1040LL*d*d),B/2*(628LL*B*B-1040LL*(B/2)*(B/2)));
                a[h]=min(Z(W(S)*100*B*B*B/(W(M)*h*width))+1,
                         Z(W(S)*629*(i+1)*B*B/(W(M>=125?48:16)*h*width))+1);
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
    bool odd=tail==4&&mmin>=62&&begin>=5900;
    Z v=tail*S/H+(odd?(L+1)/2:0);
    for(int j=1;j<=H;j+=odd?2:1)v+=min(cap[j],up(C[j],Tree[i][j]));
    if(v+goal*(S/1000)<L)return true;
    if(end-begin==1){fail=begin;badHi=v;return false;}
    int t=(begin+end)/2;
    return angular(i*2+1,t,end,L,C,cap,tail)&&angular(i*2,begin,t,L,C,cap,tail);
}
bool test(const Shape& s,int x,int y,int w,int h){
    ++nc;
    Z L=0;
    int a[7],b[7],d[7],k=0;
    for(auto [i,j,z]:s.endpoints){
        a[k]=(i*x+j*y)/100;b[k]=(i*w+j*h+99)/100;d[k]=z;
        if(z>0)L+=max(0LL,Jl(a[k])-err*(S/1000));
        else L-=Ju(b[k]);
        ++k;
    }
    badLo=L;
    if(L<=goal*(S/1000))return false;
    int l=s.kind=='D'?y:x+(s.kind=='B'?(s.K-1)*y:0);
    int first=max(s.lambda[0]*l,s.kind=='D'?x:0)/100;
    Row C,cap;
    for(int j=1;j<=H;++j){
        Z c=s.lambda.size()*S,v=c;
        for(int i=0;i<k;++i){
            Z e=hi[min(End,j*a[i])];
            c+=e;
            v+=d[i]<0?e:-(j*b[i]<=End?lo[j*b[i]]:0);
        }
        v+=2*hi[min(End,j*first)];
        C[j]=c;cap[j]=min(4*S,v)/(j*j)+1;
    }
    return angular(1,0,8192,L,C,cap,4);
}
bool reduced(const Shape& s,int x,int y,int w,int h){
    int k=s.K-1;
    int X=x/100,ky=k*y/100,Kx=s.K*x/100,kxy=(k*x+y)/100;
    int Wt=(w+99)/100,It=(s.K*h+99)/100,Kt=(s.K*w+99)/100;
    Z L=Jl(X)-err*(S/1000)+Jl(ky)-Ju(It)+Jl(kxy)-Ju(Kt);
    badLo=L;
    if(L<=goal*(S/1000))return false;
    Row C,cap;
    for(int j=1;j<=H;++j){
        auto e=[&](int t){return hi[min(End,j*t)];};
        auto f=[&](int t){return j*t<=End?lo[j*t]:0LL;};
        C[j]=S+e(X)+e(ky)+e(s.K*y/100)+e(kxy)+e(Kx);
        cap[j]=min(S+S/s.K+1,S-f(Wt)+e(ky)-f(It)+e(kxy)-f(Kt))/(j*j)+1;
    }
    return angular(1,0,8192,L,C,cap,2);
}
bool cell(const Shape& s,int x,int y,int w,int h,int u0,int u1){
    if(s.kind!='B'&&w<y)return true;
    if(s.u(x,y)>u1||s.u(w,h)<u0)return true;
    if(mmax&&(s.u(w,h)<(s.K*s.L*Q)/mmax||h<Q/mmax))return true;
    if(test(s,x,y,w,h))return true;
    if(s.kind=='D'&&reduced(s,x,y,w,h))return true;
    if(w-x<=1&&h-y<=1){
        printf("fail %d%c x%d y%d u%d L%lld U%lld arc%d\n",s.id,s.kind,x,y,s.u(w,h),badLo,badHi,fail);
        return false;
    }
    if((w-x)>=(h-y)*(s.kind=='B'?s.K-1:1)&&w-x>1||h-y<=1){
        int r=(x+w)/2;
        return cell(s,x,y,r,h,u0,u1)&&cell(s,r,y,w,h,u0,u1);
    }
    int r=(y+h)/2;
    return cell(s,x,y,w,r,u0,u1)&&cell(s,x,r,w,h,u0,u1);
}
int main(){
    tables();read_shapes();bool ok=true;
    for(auto row:vector<vector<int>>{{1,3600,500,9,75,0},{1,3600,250,16,78,500},{1,3600,125,28,150,250},{1,3600,62,51,250,125},
        {1,3600,32,87,450,62},{1,3600,25,107,545,32},{1,3600,22,119,600,25}}){
        mmax=row[5];
        mmin=row[2];err=row[3];goal=row[4];nc=na=0;build(mmin);
        for(auto& s:shapes){
            if(mmin==500)goal=14+(30000+s.K*s.L-1)/(s.K*s.L);
            int w=min(cut,(row[1]*Q+s.K-1)/s.K);
            int h=s.kind=='B'?min(cut,(row[1]*Q+s.K*(s.K-1)-1)/(s.K*(s.K-1))):w;
            if(!cell(s,0,0,w,h,row[0]*Q,row[1]*Q))ok=false;
        }
        printf("u%d..%d M%d goal%d boxes%lld angles%lld\n",row[0],row[1],mmin,mmin==500?-1:goal,nc,na);fflush(stdout);
    }
    return !ok;
}
