// Eight odd prime bases and excess fifteen, p6 > 1783500.
// Build with -O3 -mavx512f -ffp-contract=off -fopenmp and link -lgmpxx -lgmp.
#include <gmpxx.h>
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cmath>
#include <cfenv>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <numeric>
#include <immintrin.h>
#include <omp.h>

#if defined(__FAST_MATH__) || defined(NDEBUG)
#error Strict floating arithmetic and assertions required
#endif
using namespace std;
using Z=mpz_class;
using L=long;
using W=unsigned __int128;
using D=double;
static_assert(sizeof(L)==8);
#ifdef MIDDLE
constexpr int frac=54;
constexpr W H=W(1)<<frac;
constexpr L cutoff=1783500,qmax=20000000000,upperA=qmax;
#else
constexpr W H=W(1)<<64;
constexpr L cutoff=1783500, pmax=5338516, qmax=1600000000;
constexpr L upperA=800000000;
#endif
struct Power {Z p,w;}; // w=p^(a+1) at the current lower exponent
struct State {
    Z m=1,s=1,h=1,g=1;
    vector<Power> live;
    void add(const Z &p,L a,bool open) {
        Z t;
        mpz_pow_ui(t.get_mpz_t(),p.get_mpz_t(),a);
        Z w=t*p,J=(w-1)/(p-1);
        m*=t;s*=J;
        if(open){h*=p;g*=p-1;live.push_back({p,w});}
        else{h*=J;g*=t;}
    }
};
struct Stats {
    L seen=0, jobs=0, qtrials=0, proposals=0, near=0, exact=0, endpoints=0, nodes=0;
    void merge(const Stats& z) {
        seen+=z.seen;jobs+=z.jobs;qtrials+=z.qtrials;proposals+=z.proposals;
        near+=z.near;exact+=z.exact;endpoints+=z.endpoints;nodes+=z.nodes;
    }
    void print(ostream&out) const{
        out<<"p "<<seen<<" ranges "<<jobs<<" q "<<qtrials<<" proposals "<<proposals
        <<" near "<<near<<" exact "<<exact<<" last "<<endpoints<<" nodes "<<nodes<<endl;
    }
};

#ifdef PLANTED
static Z expected;
static bool recovered;
#endif
void finish(const State& t,L q,bool last,Stats &count,int depth=0) {
    assert(depth<256);
    ++count.nodes;
    Z d=2*t.m-t.s,dd=2*t.g-t.h;
    if(d<=0){
        // If one base remains the prefix itself must be deficient.
        // Otherwise a nondeficient minimum can only equal the solution.
        #ifdef PLANTED
        if(!last && d==-15 && t.m==expected)recovered=true;
        #else
        assert(last || d!=-15);
        #endif
        return;
    }
    if(!last && dd>=0)return;
    if(last && dd>0){
        Z lo=t.s/d+1,hi=(2*t.g-1)/dd;
        if(lo<=q)lo=q+1;
        if(lo>hi)return;
        if(hi-lo<=2){
            for(Z r=(lo|1);r<=hi;r+=2){
                ++count.endpoints;
                State next=t;next.add(r,2,true);
                finish(next,q,false,count,depth+1);
            }
            return;
        }
    }
    assert(!t.live.empty());
    size_t j=0;
    for(size_t i=1;i<t.live.size();++i)if(t.live[i].w<t.live[j].w)j=i;
    auto &[p,w]=t.live[j];
    Z J=(w-1)/(p-1);
    State a=t;
    a.h=a.h/p*J;a.g=a.g/(p-1)*(w/p);
    a.live.erase(a.live.begin()+j);
    finish(a,q,last,count,depth+1);
    State b=t;
    b.live[j].w*=p*p;
    b.m*=p*p;b.s=b.s/J*((b.live[j].w-1)/(p-1));
    finish(b,q,last,count,depth+1);
}
struct Range {const State &t; W x,y; D A,B;};
void exact(const Range &j,L q,Stats &count){
    ++count.exact;
    State u=j.t;u.add(Z(q),2,true);
    finish(u,q,true,count);
}
inline bool hit(W numhi,W numlo,W small,W large,L q){
    assert(small>0 && large<=2*small);
    W r=numhi/small;
    if(r<=W(q))return false;
    return r*large+16*(large/q+1)>=numlo;
}
inline void filter(const Range &j,L q,Stats &count){
    ++count.proposals;
    W v=H*q;
    if(v<j.y+H){++count.near;exact(j,q,count);return;}
    const W hi=j.y*(q-1),lo=j.x*(q-1),den=v-j.y,up=v-j.x;
    W square=W(q)*q;
    // For exponent >=4 the correction term is bounded by H/q^3 + 1.
    if(hit(hi,lo,den,up+H/(square*q)+1,q) ||
       hit(hi,lo,den+(j.x-H)/square,up+(j.y-H)/square+1,q))
        exact(j,q,count);
}

void scan(const Range &j,const D* p,const D* end,Stats &count) {
    count.qtrials+=end-p;
    for(;p!=end && *p<=j.B+2;p++)filter(j,L(*p),count);
    const D A=j.A,B=j.B;
    while(end-p>=8){
        D x=*p,u=x-B;
        D width=4.01*B*B*((B-A)+1/x)/(u*u)+16.1/x;
        D maxR=B*(x-1)/u;
        D error=0x1p-48*(maxR+1);
        D margin=1.001*width+8*error;
        auto stop=upper_bound(p,end,B+u*1.5);
        if(stop-p<8)stop=p+8;
        auto bv=_mm512_set1_pd(B),mv=_mm512_set1_pd(margin),one=_mm512_set1_pd(1),sv=_mm512_set1_pd(2*error);
        for(;stop-p>=8;p+=8){
            __m512d v=_mm512_loadu_pd(p);
            __m512d top=_mm512_mul_pd(bv,_mm512_sub_pd(v,one));
            __m512d R=_mm512_add_pd(sv,_mm512_div_pd(top,_mm512_sub_pd(v,bv)));
            __m512d fl=_mm512_floor_pd(R);
            unsigned mask=_mm512_cmp_pd_mask(_mm512_sub_pd(R,fl),mv,_CMP_LE_OQ);
            while(mask){int i=__builtin_ctz(mask);mask&=mask-1;filter(j,L(p[i]),count);}
        }
    }
    for(;p!=end;p++)filter(j,L(*p),count);
}
W scale(const Z& n) {
    assert(n>0 && mpz_sizeinbase(n.get_mpz_t(),2)<=96);
    Z high=n>>64;return (W(high.get_ui())<<64)+n.get_ui();
}
#ifndef MIDDLE
void run(const State& t,L p,const vector<D>&primes,Stats &count) {
    Z d=2*t.m-t.s,dd=2*t.g-t.h;
    assert(d>0 && dd>0);
    Z lo=t.s/d+1, hi=(4*t.g-1)/dd;
    if(lo<=p)lo=p+1;
    if(lo>hi)return;
    Z a=(t.m<<65)/d,b=(t.g<<65)/dd+1;
    W x=scale(a),y=scale(b);
    assert(y>x && x>=H && (y-x)<H/1024 && y<H*upperA && hi<qmax);
    D A=ldexp(a.get_d(),-64),B=nextafter(ldexp(b.get_d(),-64),INFINITY);
    auto begin=lower_bound(primes.begin(),primes.end(),lo.get_si());
    auto end=upper_bound(begin,primes.end(),hi.get_si());
    ++count.jobs;
    scan({t,x,y,A,B},primes.data()+(begin-primes.begin()),primes.data()+(end-primes.begin()),count);
}
#endif
vector<D> sieve(L limit) {
    vector<D> primes;
    if(limit>100000000)primes.reserve(80000000);
    vector<bool> flags(limit/2+1);
    for(L p=3;p*p<=limit;p+=2)if(!flags[p/2])
        for(L j=p*p;j<=limit;j+=2*p)flags[j/2]=true;
    for(L p=3;p<=limit;p+=2)if(!flags[p/2])primes.push_back(p);
    return primes;
}

#ifndef TESTING
int main(int argc,char**argv){
    assert(argc==3);
    int first=atoi(argv[1]),last=atoi(argv[2]);assert(0<=first && first<=last && last<12);
    auto primes=sieve(qmax);
    L begin=upper_bound(primes.begin(),primes.end(),cutoff)-primes.begin();
    L end=upper_bound(primes.begin(),primes.end(),pmax)-primes.begin();
    cout<<"primes "<<primes.size()<<" sixth "<<end-begin<<endl;
    int id=-1;
    for(L a:{10,12,46})for(L b:{10,36})for(L c:{6,22}){
        ++id;if(id<first || id>last)continue;
        State t;
        t.add(3,10,false);t.add(7,a,a==46);t.add(17,2,false);
        t.add(19,b,b==36);t.add(53,c,c==22);
        Stats total;
        #pragma omp parallel
        {
            Stats count;
            assert(fegetround()==FE_TONEAREST);
            #pragma omp for schedule(dynamic,32)
            for(L i=begin;i<end;i++){
                L p=primes[i];++count.seen;
                Z J=Z(p)*p+p+1;
                if(J%5!=0 && J%9!=0 && gcd(J,t.m)<=3){
                    Z v=(J%3==0)?Z(J/3):J;
                    if(mpz_si_kronecker(-30,v.get_mpz_t())==1){
                        State x=t;x.add(Z(p),2,false);
                        run(x,p,primes,count);
                    }
                }
                State y=t;y.add(Z(p),4,true);run(y,p,primes,count);
            }
            #pragma omp critical
            total.merge(count);
        }
        cout<<id<<" 7^"<<a<<" 19^"<<b<<" 53^"<<c<<" ";total.print(cout);
    }
}
#endif
