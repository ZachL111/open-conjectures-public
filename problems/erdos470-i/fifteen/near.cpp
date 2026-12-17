// Exact arithmetic with GMP and two unsigned 64-bit limbs, IEEE binary64 outer intervals.
#include <gmpxx.h>
#include <cstdio>
#include <iostream>
#include <vector>
#include <numeric>
#include <algorithm>
#include <cmath>
#include <cassert>
#include <cfenv>
#include <fstream>
#include <limits>
#include <ctime>
#include <map>
#include <cstdint>
#ifdef NDEBUG
#error assertions required
#endif
#ifdef __FAST_MATH__
#error strict IEEE binary64 required
#endif
using namespace std;
using Z=mpz_class;
using L=long;
using U=unsigned long;
using V=__uint128_t;
using I=__int128_t;
using D=double;
static_assert(sizeof(L)==8 && sizeof(double)==8 && numeric_limits<double>::is_iec559);
constexpr L LO=1777902,HI=1783500;
Z powi(L p,int a){Z w;mpz_ui_pow_ui(w.get_mpz_t(),p,a);return w;}
Z geo(L p,int a){return (powi(p,a+1)-1)/(p-1);}
map<L,vector<int>> bad; Z small=1;
vector<L> bases;
void init(){
    ifstream in("exclusions.txt");
    assert(in);
    L p,a;Z w;
    while(in>>p>>a>>w){
        Z j=geo(p,a);
        if(w==0)assert(j%5==0||j%9==0||gcd(j,Z(7*17*19*53))!=1);
        else assert(w>1&&j%w==0&&mpz_si_kronecker(-30,w.get_mpz_t())==-1);
        bad[p].push_back(a);
    }
    assert(in.eof());
    for(auto p:{7,19,53})for(int a=(p==53?6:10);a<(p==53?22:p==7?46:36);a+=2)
        if(!(p==7&&(a==10||a==12)) && !(p==19&&a==10)&& !(p==53&&a==6))
            assert(find(bad[p].begin(),bad[p].end(),a)!=bad[p].end());
    vector<bool> sieve(HI+1,true);
    for(L i=2;i<=HI;i++)if(sieve[i]){
        for(L j=i*i;j<=HI;j+=i)sieve[j]=false;
        if(i<2000&&mpz_si_kronecker(-30,Z(i).get_mpz_t())<0)small*=i;
        if(i>=LO)bases.push_back(i);
    }
}
struct Open {Z p;Z w;}; // w=p^(a+1)
struct State {Z m=1,s=1,h=1,g=1,f=1; vector<Open> live;};
void include(State &t,L p,int a,bool fixed){
    Z z=powi(p,a), j=(p*z-1)/(p-1);
    t.m*=z;t.s*=j;
    if(fixed){ t.h*=j;t.g*=z;t.f*=j;}
    else{ t.h*=p;t.g*=p-1;t.live.push_back({p,z*p});}
}
bool can(const State &t,const Z &j){
    if(j%5==0||j%9==0||(t.f%3==0&&j%3==0))return false;
    Z a=j%3==0?Z(j/3):j;
    if(mpz_si_kronecker(-30,a.get_mpz_t())!=1)return false;
    if(gcd(a,t.m)!=1||gcd(a,small)!=1)return false;
    return true;
}
L count6,count7,count8,calls,nearTrials;
void split(const State &t,void(*run)(const State&)){
    size_t i=0;
    for(size_t k=1;k<t.live.size();k++)if(t.live[k].w<t.live[i].w)i=k;
    auto &[p,w]=t.live.at(i);
    Z j=(w-1)/(p-1);
    State v=t;
    if(can(t,j)){
        v.live[i]=v.live.back();v.live.pop_back();
        v.h=v.h/p*j; v.g=v.g/(p-1)*(w/p);v.f*=j;run(v);
    }
    v=t;
    Z u=Z(p)*p;
    v.live[i].w*=u;
    v.m*=u;
    v.s=t.s/j*((w*u-1)/(p-1));
    run(v);
}
void last(const State&t){
    ++count8;
    if(t.s>=2*t.m){assert(t.s!=2*t.m+15);return;}
    if(t.h<=2*t.g)return;
    split(t,last);
}
void penultimate(const State&t){
    ++count7;
    Z d=2*t.m-t.s,D=2*t.g-t.h;
    if(d<=0)return;
    if(D<=0){split(t,penultimate);return;}
    Z hi=(2*t.g-1)/D;
    if(t.s+hi*(t.s-hi*d)>15)return;
    Z lo=t.s/d+1;
    if(lo>hi)return;
    if(hi-lo>2){split(t,penultimate);return;}
    for(Z r=(lo|1);r<=hi;r+=2){
        if((r+1)*t.s-r*r*d>15 || t.f%r==0)continue;
        if(!mpz_probab_prime_p(r.get_mpz_t(),8))continue;
        State v=t;
        v.m*=r*r;v.s*=r*r+r+1;v.h*=r;v.g*=r-1;
        v.live.push_back({r,r*r*r});last(v);
    }
}
L order, residue=0, stride=1, cutoff=20000000000;
void job(const State &t,const Z &n,const Z &d,L K);
void six(const State&t){
    ++calls;
    Z z=2*t.m-t.s,d=2*t.g-t.h,n=2*t.g;
    assert(z>0&&d>0);
    Z B=n/d;
    assert(B>100000000 && B<3000000000000L);
    L K=B.get_si();
    Z H=n*z-2*t.m*d, G=d*z,HH=H*H;
    // beta-alpha <= 1/K^(5/2).
    if(HH*B*B*B*B*B > G*G){split(t,six);return;}
    ++count6;
    job(t,n,d,K);
}
long ids[12];void all(){
    L i=0;
    for(L p:bases){
      if(i++%stride!=residue)continue;
      int id=-1;for(int a:{10,12,46})for(int b:{10,36})for(int c:{6,22}){
        ++id;State t;
        include(t,3,10,true);include(t,7,a,a<46);include(t,17,2,true);
        include(t,19,b,b<36);include(t,53,c,c<22);
        if(t.f%p==0)continue;
        if(t.s>=p*(2*t.m-t.s))continue;
        for(int e:{2,4}){
            State v=t;
            if(e==2&&!can(v,geo(p,2)))continue;
            include(v,p,e,e==2);
            assert(2*v.g>v.h);
            if((4*v.g-1)/(2*v.g-v.h)>=cutoff){++ids[id];six(v);}
        }
      }
    }
}

struct Conv {L denom,num,step;D rem;bool nonpositive;};
struct Slope {
    L J;
    vector<Conv> v;
    size_t ptr=0;
    Slope(const Z &n, const Z &d, int a) {
        // (beta - a*(beta-1)/beta^2 -1)/4.
        Z U=(n-d)*(n*n-a*d*d), V=4*d*n*n;
        Z whole=U/V;
        assert(0<=whole && whole<1000000000000L);
        J=whole.get_si();
        U%=V;
        // Exact convergents. Store numerator, denominator, negative inverse.
        Z x=U,y=V;
        Z p=0,q=1,u=1,w=0;
        while(q<=(Z(1)<<54)){
            Z rem=U*q-V*p;
            mpq_class t(rem,V);t.canonicalize();
            Z step;
            if(q==1)step=0;
            else {
                assert(mpz_invert(step.get_mpz_t(),p.get_mpz_t(),q.get_mpz_t()));
                step=q-step;
            }
            v.push_back({q.get_si(),p.get_si(),step.get_si(),t.get_d(),rem<=0});
            if(x==0)break;
            Z l=y/x;
            y%=x;swap(x,y);
            u+=p*l;swap(p,u);
            w+=q*l;swap(q,w);
        }
        ptr=v.size()-1;
    }
    const Conv& choose(L T) {
        while(ptr>0 && v[ptr].denom>T)--ptr;
        assert(v[ptr].denom<=T && fabs(v[ptr].rem)*T<1.00001);
        return v[ptr];
    }
};

L blocks,patterns,steps,choices,discs,matches;
bool possibleSq[4096];
#ifdef CHECK_NEAR
L targetQ,targetR,fromPole,fromBand;
#endif
bool is_square(V z){
    if(!possibleSq[U(z)&4095])return false;
    ++discs;
    if(!z)return true;
    D a=sqrt(D(z));
    U b=U(a);
    if(b==0)return false;
    // If z=t^2, one integer Newton step gives t.
    U c=(b+U(z/b))>>1;
    return V(c)*c==z;
}
void inspect(const State &t, L K,L x,L y,L c,L k,const Slope &f,const Conv &cv) {
    if(!(c&1))return;
    ++choices;
    I top=I(c)*cv.num+k;
    if(top<0)return;
    V w=V(c)*f.J+V(top/cv.denom);
    V j=(c-1)/2;
    if(j*j<4*w)return;
    V z=j*j-4*w;
    if(!is_square(z))return;
    // Re-run the full last-prime test on the recovered smaller root.
    Z z0=U(z>>64);z0<<=64; z0+=U(z);
    Z q=Z((c-1)/2+1)-sqrt(z0);
    if(q<K+x || q>K+y)return;
    ++matches;
#ifdef CHECK_NEAR
    if(q==targetQ && c-q+1==targetR) ++fromBand;
    return;
#endif
    if(!mpz_probab_prime_p(q.get_mpz_t(),8))return;
    State v=t;include(v,q.get_si(),2,false);penultimate(v);
}
void visit_band(const State&t,L K,L x,L y,L lo,L hi,D low,D high,int a,const Slope &f,const Conv &cv){
    L d=cv.denom;
    L shift=(3*a*d)/4;
    D rest=D(3*a*d-4*shift)*.25;
    L j=L(ceil(low+rest))+shift;
    L last=L(floor(high+rest))+shift;
    // The unsaturated hyperbola lies strictly below the upper slope.
    if(!a && cv.nonpositive && last>=0)last=-1;
    if(j>last)return;
    patterns+=last-j+1;
    L jump=cv.step;
    L z=L((I(jump)*j-lo)%d);
    if(z<0)z+=d;
    for(;j<=last;++j){
        L start=lo+z,stop=hi;
        // When the convergent has a small denominator, invert the band as well.
        if(hi-lo>100*d && fabs(cv.rem)>1e-100){
            D u=cv.rem*D(lo),v=cv.rem*D(hi);
            D l=(D(j-shift)-rest-(high-max(u,v))-0.00001)/cv.rem;
            D h=(D(j-shift)-rest-(low-min(u,v))+0.00001)/cv.rem;
            L lower=L(clamp(min(l,h),0.,4.1e18));
            stop=min(hi,L(clamp(max(l,h),0.,4.1e18))+1);
            if(start<lower)start+=(lower-start+d-1)/d*d;
        }
        for(L c=start;c<=stop;c+=d){
            ++steps;
            inspect(t,K,x,y,c,j,f,cv);
        }
        z+=jump;
        if(z>=d)z-=d;
    }
}
vector<L> presieve;
void pole(const State&t,const Z&n,const Z&d,L K,L stop){
    vector<bool> is(stop+1,true);
    L start=K-1;
    for(auto p:presieve)
        for(L z=(p-start%p)%p;z<=stop;z+=p)is[z]=false;
    for(L i=0;i<=stop;i++)if(is[i]){
        L q=start+i;
#ifdef CHECK_NEAR
        if(q!=targetQ)continue;
#endif
        ++nearTrials;
        if(q>K){
            Z R=(n*(q-1)-1)/(d*q-n);
            Z Q=Z(q)*q,S=t.s*(Q+q+1),D=2*t.m*Q-S;
            if(D<=0||R<=q||S+R*(S-R*D)>15)continue;
            if(!mpz_probab_prime_p(Z(q).get_mpz_t(),8))continue;
        }
        if(t.f%q==0)continue;
#ifdef CHECK_NEAR
        ++fromPole;
        continue;
#endif
        State v=t;include(v,q,2,false);penultimate(v);
    }
}

void job(const State&t,const Z&n,const Z&d,L K){

    ++order;
    L first=3*L(sqrt(K))+5;
    assert((first-1)*(first-1)>=9*K);
    pole(t,n,d,K,first);
    Slope f[2]={{n,d,0},{n,d,1}};
    D B=K;
    for(L x=first;x<=K+1;){
        ++blocks;
        D h=D(x),root=sqrt(h);
        L y=min(K+1,x+L(root));
#ifdef CHECK_NEAR
        if(targetQ<K+x || targetQ>K+y){x=y+1;continue;}
#endif
        D w=D(y);
        D L0=2*B-2+h+(B-1)*(B-2)/(w+1)-4*B/((h-1)*(h-1));
        D U0=2*B+w+B*(B+1)/(h-1);
        L lo=L(L0*(1-0x1p-44))-2,hi=L(U0*(1+0x1p-44))+2;
        assert(lo>0&&hi<4000000000000000000L && lo<=hi);
        D t0=h*h/(B*(B+h)),t1=w*w/(B*(B+w));
        L T=L(B*B/(h*root))+1;
        assert(0<T&&T<(1L<<54));
        for(int a=0;a<2;a++){
            auto &g=f[a];auto &v=g.choose(T);
            D b=D(v.denom);
            D u=v.rem*D(lo),z=v.rem*D(hi);
            D eps=6*b/B+0.00001;
            D r=min(u,z)-eps,s=max(u,z)+eps;
            D l=b*.25*t0,h=b*.25*t1;
            assert(max(fabs(u),fabs(z))<20000000 && h<2000000);
            visit_band(t,K,x,y,lo,hi,r,s,a,g,v);
            visit_band(t,K,x,y,lo,hi,r+(a?l:-h),s+(a?h:-l),a,g,v);
        }
        x=y+1;
    }
}
void setup(){
    init();
    for(int a=0;a<4096;a++)possibleSq[a*a%4096]=true;
    for(L i=2;i<10000;i++){
        bool ok=true;
        for(L p:presieve)if(i%p==0)ok=false;
        if(ok)presieve.push_back(i);
    }
}
#ifndef CHECK_NEAR
int main(int argc,char**argv){
    assert(argc==4 && fegetround()==FE_TONEAREST);
    residue=atol(argv[1]); stride=atol(argv[2]); cutoff=atol(argv[3]);
    assert(0<=residue && residue<stride && cutoff==20000000000L);
    setup();
    all();
    cout<<"initial";for(auto val:ids)cout<<" "<<val;cout<<endl;
    cout<<"residue "<<residue<<" stride "<<stride<<" cutoff "<<cutoff<<" calls "<<calls
        <<" leaves "<<count6<<" tasks "<<order<<" pole "<<nearTrials
        <<" blocks "<<blocks<<" patterns "<<patterns<<" choices "<<choices<<" steps "<<steps
        <<" discs "<<discs<<" matches "<<matches<<" penultimate "<<count7<<" last "<<count8<<endl;
}

#endif
