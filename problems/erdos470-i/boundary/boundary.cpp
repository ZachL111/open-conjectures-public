// Test the two exceptional supports from the boundary theorem of the three-prime paper.
#include <cstdint>
#include <cstdlib>
#if defined(NDEBUG)
#error Keep assertions enabled
#endif
#include <gmpxx.h>
#include <cassert>
#include <iostream>
#include <vector>
#include <cmath>
#include <algorithm>
using namespace std;
using Z=mpz_class;
using L=long;
struct Item{Z p; Z w; // w = p^(a+1) at the current lower exponent
};
struct State{Z m=1,s=1,g=1,h=1,f=1; vector<Item> live;};
int C;  // inverse width of the stopping interval
L loQ=100001,hiQ,E;
void add(State &t,L p,L a,bool open){
    Z z;
    mpz_ui_pow_ui(z.get_mpz_t(),p,a);
    Z w=z*p,J=(w-1)/(p-1);
    t.m*=z;t.s*=J;
    if(open){t.h*=p;t.g*=p-1;t.live.push_back({p,w});}
    else{t.h*=J;t.g*=z;t.f*=J;}
}
bool can(const State &t){Z k=gcd(t.m,t.f);return E%k==0;}
L calls=0,roots=0;
void walk(const State&t);
void split(const State&t,void (*run)(const State&)){
 assert(!t.live.empty());
 size_t k=0;for(size_t i=1;i<t.live.size();++i)if(t.live[i].w<t.live[k].w)k=i;
 auto &[p,w]=t.live[k];Z J=(w-1)/(p-1);
 State a=t;
 a.h=a.h/p*J;a.g=a.g/(p-1)*(w/p);a.f*=J;a.live.erase(a.live.begin()+k);
 if(can(a))run(a);
 State b=t;b.live[k].w*=p;b.m*=p;b.s=b.s/J*((w*p-1)/(p-1));run(b);
}

using U=unsigned long;
using W=__uint128_t;
static_assert(sizeof(L)==8);
constexpr U H=1UL<<32;
L tried,kept,checks,endpoints,nodes,bare,nearby;
int which;
vector<L> primes;
L currentQ;
void finalbase(const State &t){
    ++nodes;
    Z d=2*t.m-t.s;
    if(d<=0){
        if(!which)assert(d!=-6 && d!=-18);
        else assert(d!=-10);
        return;
    }
    if(t.h<=2*t.g)return;
    split(t,finalbase);
}
void last(const State &t){
    ++checks;
    Z d=2*t.m-t.s;
    if(d<=0)return;
    Z D=2*t.g-t.h;
    if(D<=0){split(t,last);return;}
    // Settle the extra deficiency alternative in support A first.
    if(!which&&t.m*D<=10*t.g){
        ++bare;
        assert(d>10);
        split(t,last);return;
    }
    Z lo=(t.s-18+d-1)/d,hi=(2*t.g-1)/D;
    if(lo<=currentQ)lo=currentQ+1;
    if(lo>hi)return;
    if(hi-lo>2){split(t,last);return;}
    for(Z r=(lo|1);r<=hi;r+=2){
        ++endpoints;
        State u=t;
        u.m*=r;u.s*=r+1;u.h*=r;u.g*=r-1;
        u.live.push_back({r,r*r});
        finalbase(u);
    }
}
inline bool candidate(U q,W A,W B,U F,U G) {
    assert(G>=H && F>=G && F<=2*G);
    U z=U(B/G);  // upper bound on r+1 for exponent one, r otherwise
    return z>q && W(z)*F+19*(F/q+1)>=A;
}
inline bool possible(U q,U x,U y){
    U v=H*q;
    if(v<y+H){++nearby;return true;}
    W A=W(x)*(q-1),B=W(y)*(q-1);
    U den=v-y,up=v-x,T=q*q;
    if(candidate(q,A,B,up+(y-H)/q+1,den+(x-H)/q))return true;
    if(candidate(q,A,B,up+(y-H)/T+1,den+(x-H)/T))return true;
    return candidate(q,A,B,up+1,den);
}
void walk(const State&t){
    ++calls;
    Z d=2*t.m-t.s,D=2*t.g-t.h;
    if(d<=0)return;
    Z left=t.s/d+1;
    if(left>hiQ)return;
    if(left<loQ)left=loQ;
    if(D<=0){split(t,walk);return;}
    Z right=(4*t.g-1)/D;
    if(right>hiQ)right=hiQ;
    if(right<left)return;
    if((t.g*d-t.m*D)*2*C>d*D){split(t,walk);return;}
    Z a=(2*t.m*H)/d,b=(2*t.g*H)/D+1;
    assert(a>H&&a<b&&b<(Z(1)<<61)&&b-a<H/1024);
    U x=a.get_ui(),y=b.get_ui();
    // The only enumeration of primes. The last base may be any odd integer.
    ++roots;
    auto first=lower_bound(primes.begin(),primes.end(),left.get_si());
    auto end=upper_bound(first,primes.end(),right.get_si());
    tried+=end-first;
    for(auto it=first;it!=end;++it){
        U q=*it;
        if(!possible(q,x,y))continue;
        ++kept;
        if(t.f%q==0)continue;
        State u=t;add(u,q,1,true);
        currentQ=q;
        last(u);
    }
}
void init(int part){
    State t;
    if(!part){
        add(t,3,12,true);add(t,11,4,true);add(t,13,4,true);add(t,23,3,true);add(t,29,3,true);add(t,31,5,true);
        hiQ=479748997;E=18;
        for(auto p:{3,31})for(int a=(p==3?9:3);a<(p==3?12:5);a++){
            Z w;mpz_ui_pow_ui(w.get_mpz_t(),p,a+1);
            Z j=(w-1)/(p-1);
            assert(E%gcd(j,t.m)!=0);
        }
    }
    else{
        add(t,5,1,false);add(t,7,7,true);add(t,11,4,false);add(t,13,4,true);add(t,17,2,false);add(t,19,3,true);add(t,29,3,true);add(t,31,1,false);
        hiQ=128398865;E=10;
    }
    which=part;
    calls=roots=tried=kept=checks=endpoints=nodes=bare=nearby=0;
    walk(t);
    cout<<"part "<<part<<" precision "<<C<<" visits "<<calls<<" ranges "<<roots
        <<" primes "<<tried<<" near "<<nearby<<" passed "<<kept
        <<" last "<<checks<<" tiny "<<bare<<" endpoints "<<endpoints<<" final "<<nodes<<endl;
}
#ifndef UNIT_TEST
int main(int argc,char**argv){
    assert(argc==3);
    int part=atoi(argv[1]);C=atoi(argv[2]);
    assert(part>=0&&part<=2&&C>=2000);
    const L bound=part==1?128398865:479748997;
    vector<bool> mark(bound/2+1);
    for(L i=3;i*i<=bound;i+=2)if(!mark[i/2])
        for(L j=i*i;j<=bound;j+=2*i)mark[j/2]=true;
    for(L i=loQ;i<=bound;i+=2)if(!mark[i/2])primes.push_back(i);
    if(part!=1)init(0);
    if(part!=0)init(1);
}
#endif
