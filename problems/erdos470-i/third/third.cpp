// C++17, GMP, strict IEEE 754 and AVX-512F. Assertions required.
#include <gmpxx.h>
#include <vector>
#include <map>
#include <iostream>
#include <fstream>
#include <algorithm>
#include <cmath>
#include <cfenv>
#include <cassert>
#include <ctime>
#include <omp.h>
#include <numeric>
#include <immintrin.h>
#ifdef NDEBUG
#error Assertions required
#endif
#ifdef __FAST_MATH__
#error Strict IEEE 754 required
#endif
using namespace std;
using Z = mpz_class;
using L = long;
using D = double;
static_assert(sizeof(L)>=8);
struct Open {Z p; Z w;};
using Set = vector<Open>;
// w is p^(a+1) for currently open exponent a.
struct State {Z m,s,h,g,f;Set live;L lo;};
using W=unsigned __int128;
#ifdef SEVEN
constexpr int rank_count=7;
#else
constexpr int rank_count=8;
#endif
constexpr L limit=200000000;
constexpr int frac=47;
constexpr W H=W(1)<<frac;
constexpr L qmax=1L<<39;
struct Job {State t;L lo,hi;D A,B;W a,b;};
W scaled(const Z &s){
    Z v=s>>32;
    return (W(v.get_ui())<<32) + (s.get_ui()&0xffffffffUL);
}
vector<Job> jobs;
vector<pair<State,pair<L,L>>> pending;
L e;
struct Stats {
    L cnt[9]{},tests=0,proposals=0,ranges=0,kept=0,largest=0,endpoints=0,near=0;
    void add(const Stats& z) {
        for(int i=0;i<9;i++)cnt[i]+=z.cnt[i];
        tests+=z.tests;proposals+=z.proposals;ranges+=z.ranges;kept+=z.kept;
        largest=max(largest,z.largest);endpoints+=z.endpoints;near+=z.near;
    }
    void report(){
        cout<<"E "<<e<<" nodes";
        for(L n:cnt)cout<<" "<<n;
        cout<<" pair_ranges "<<ranges<<" max_upper "<<largest<<" q_scans "<<tests<<" proposed "<<proposals<<" near "<<near<<" exact "<<kept<<" terminal "<<endpoints<<endl;
    }
};
thread_local Stats total;
Z bad;
map<L,vector<Z>> table;
vector<D> primes;
void init() {
    vector<bool> marked(limit+1);primes.reserve(12000000);
    bad=1;
    for(L p=3;p<=limit;p+=2) if(!marked[p]) {
        if(primes.size()<200) {Z q=p; if(mpz_si_kronecker(-2*e,q.get_mpz_t())<0) bad*=q;}
        primes.push_back(p);
        for(L j=p*p;j<=limit;j+=2*p) marked[j]=1;
    }
    ifstream in("roots.txt");
    assert(in);
    L t,p,b;Z v;
    while(in>>t>>p>>b>>v) if(t==e) {
        Z w, j;
        mpz_ui_pow_ui(w.get_mpz_t(),p,b+1);
        j=(w-1)/(p-1);
        assert(v>1&&j%v==0&&mpz_si_kronecker(-2*e,v.get_mpz_t())<0);
        table[p].push_back(w);
    }
    assert(in.eof());
}
bool can(const State &t,const Z &p,const Z &w,const Z &j){
    if(p<50) {
        auto i=table.find(p.get_si());if(i!=table.end()&&binary_search(i->second.begin(),i->second.end(),w))return false;
    }
    if(j%e==0)return false;
    if(mpz_si_kronecker(-2*e,j.get_mpz_t())!=1)return false;
    if(gcd(j,t.m)!=1||gcd(j,bad)!=1)return false;
    return true;
}
void visit(const State &t,int r);
void add(const State &t,L q,int r){
    if(t.f%q==0)return;

    Z z=q; z*=q;
    if(r==1 && ((q+1)*t.s-z*(2*t.m-t.s))>e)return;
    if(r>=3){
        Z cap;mpz_ui_pow_ui(cap.get_mpz_t(),q,26);
        while(z<cap && !can(t,q,z*q,(q*z-1)/(q-1)))z*=q*q;
    }
    Set v=t.live;
    v.push_back({q,q*z});
    visit({t.m*z,t.s*((q*z-1)/(q-1)),t.h*q,t.g*(q-1),t.f,move(v),q+2},r-1);
}
#ifdef PLANTED
Z expected;
bool recovered;
#endif
void exact(const Job &j,L q){
    ++total.kept;
    add(j.t,q,2);
}
#if defined(WHEEL23) || defined(FINAL3)
constexpr unsigned long period=255255;
unsigned char gap[period];
#endif
inline bool hit(W numhi,W numlo,W small,W large,L q){
    assert(small>0 && large<=2*small);
    W r=numhi/small;
    if(r<=W(q))return false;
#if defined(WHEEL23) || defined(FINAL3)
    if(r<=(W(1)<<64)-1){
        if(!(r&1))--r;
        W step=gap[static_cast<unsigned long>(r)%period];
        if(r<=step)return false;
        r-=step;
        if(r<=W(q))return false;
    }
    return r*large+3*(large/q+1)>=numlo;
#else
    return r*large+5*(large/q+1)>=numlo;
#endif
}
inline void filter(const Job &j,L q){
    ++total.proposals;
    W v=H*q;
    if(v<j.b+H || j.b-j.a>=H/2){++total.near;exact(j,q );return;}
    const W hi=j.b*(q-1),lo=j.a*(q-1),den=v-j.b,up=v-j.a;
    W square=W(q)*q;
    // For exponent >=4 the correction term is bounded by H/q^3 + 1.
    if(hit(hi,lo,den,up+H/(square*q)+1,q) ||
#if defined(WHEEL23) || defined(FINAL3)
       (q%3!=1 && hit(hi,lo,den+(j.a-H)/square,up+(j.b-H)/square+1,q)))
#else
       hit(hi,lo,den+(j.a-H)/square,up+(j.b-H)/square+1,q))
#endif
        exact(j,q );
}

void scan(const Job &j,const D* p,const D* end) {
    total.tests+=end-p;
    for(;p!=end && *p<=j.B+2;p++)filter(j,L(*p) );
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
            while(mask){int i=__builtin_ctz(mask);mask&=mask-1;filter(j,L(p[i]) );}
        }
    }
    for(;p!=end;p++)filter(j,L(*p) );
}
void visit(const State &t,int r){
    ++total.cnt[r];
    auto &[m,s,h,g,f,live,pl]=t;
    Z d=2*m-s,dd=2*g-h;
    if(d<=0) {
#ifdef PLANTED
        if(r==0&&d==-e&&m==expected)recovered=true;
#else
        assert(r>0||d!=-e);
#endif
        return;
    }
    Z hi=0,lo=0;
    if(!r){if(dd>=0)return;}
    else if(dd>0) {
        hi=(2*g*r-1)/dd;
        if(hi<pl)return;
        lo=s/d+1;
        if(lo<pl)lo=pl;
        if(lo>hi)return;
        if(r==1 && s+hi*(s-hi*d)>e)return;
    }
    if(!live.empty()){
        size_t i=0;
        for(size_t a=1;a<live.size();a++)if(live[a].w<live[i].w)i=a;
        auto &[p,w]=live[i];
        if(dd<=0 || (r==1 && hi>lo+2) || (r>1 && w*d<20*m) || (r==2 && w*d*d*d<2*m*m*m)) {
            Z j=(w-1)/(p-1);
            Set v=live;
            if(can(t,p,w,j)){
                v[i]=v.back();v.pop_back();
                visit({m,s,h/p*j,g/(p-1)*(w/p),f*j,move(v),pl},r);
            }
            Z step=p; step*=p;
            // Skip inadmissible small powers.
            if(p<10000 && r>=2){
                Z wlim;mpz_ui_pow_ui(wlim.get_mpz_t(),p.get_ui(),42);
                while(w*step<wlim&&!can(t,p,w*step,(w*step-1)/(p-1)))step*=p*p;
            }
            Set z=live;
            z[i].w*=step;
            visit({m*step,s/j*((w*step-1)/(p-1)),h,g,f,move(z),pl},r);
            return;
        }
    }
    assert(r>0&&dd>0);
    if(r==1) {
        ++total.endpoints;
        assert(hi-lo<100);
        for(Z v=(lo|1);v<=hi;v+=2) if(mpz_probab_prime_p(v.get_mpz_t(),8)) {
            if(v<(Z(1)<<62))add(t,v.get_si(),1);
            else {
                Z z=v*v;
                if(t.f%v==0||(v+1)*s-z*d>e)continue;
                Set a=live; a.push_back({v,v*z});
                visit({m*z,s*(z+v+1),h*v,g*(v-1),f,move(a),0},0);
            }
        }
        return;
    }
    assert(hi<qmax);
    L a=lo.get_si(),b=hi.get_si();
    if(r==2){
        ++total.ranges;
        total.largest=max(total.largest,b);
        Z x=(m<<(frac+1))/d,y=(g<<(frac+1))/dd+1;
        assert(x>0 && y>x && y<(Z(qmax)<<frac));
        D A=ldexp(x.get_d(),-frac),B=nextafter(ldexp(y.get_d(),-frac),INFINITY);
        Job j{t,a,b,A,B,scaled(x),scaled(y)};
        if(b<=limit) {
            auto i=lower_bound(primes.begin(),primes.end(),a),k=upper_bound(i,primes.end(),b);
            scan(j,primes.data()+(i-primes.begin()),primes.data()+(k-primes.begin()));
        } else {
            #pragma omp critical(jobs)
            jobs.push_back(move(j));
        }
        return;
    }
    assert(b<=limit);
    if(r==3){
#ifdef SQUARE3
        if(b>250000){
            assert(e==11 && rank_count==8);
            Z z=m;
            cout<<"retained";
            for(L base:{3,5,19,41,43}){
                L v=0;
                while(z%base==0){++v;z/=base;}
                assert(v>0);
                bool open=any_of(live.begin(),live.end(),[&](const Open& u){return u.p==base;});
                cout<<" "<<base<<"^"<<v<<(open?"+":"");
            }
            assert(z==1);
            cout<<" interval "<<a<<" "<<b<<endl;
            return;
        }
#endif
        L i=lower_bound(primes.begin(),primes.end(),a)-primes.begin();
        L k=upper_bound(primes.begin(),primes.end(),b)-primes.begin();
        for(;i<k;i+=32)pending.push_back({t,{i,min(k,i+32)}});
        return;
    }
    for(auto it=lower_bound(primes.begin(),primes.end(),a);it!=primes.end()&&*it<=b;++it) {
        L q=*it;
        if(r==rank_count-1&&q!=5)continue;
#ifdef SQUARE3
        if(r==rank_count-2&&q!=17&&q!=19)continue;
#elif defined(SEVEN) || defined(PRIME23) || defined(WHEEL23)
        if(r==rank_count-2&&(rank_count==8?q!=23:q<23))continue;
#else
        if(r==rank_count-2&&(rank_count==8?q!=29:q<29))continue;
#endif
        add(t,q,r);
    }
}
void large(Stats& sum){
    if(jobs.empty())return;
    constexpr L N=255255*2,group=512;
    vector<unsigned char> wheel(N,1);
    for(L i=0;i<N;i++)if(gcd(2*i+1,255255L)!=1)wheel[i]=0;
    const L last=sum.largest;
    vector<vector<int>> index(last/(2*N*group)+1);
    for(L i=0;i<L(jobs.size());++i){
        auto& j=jobs[i];
        for(L k=j.lo/(2*N*group);k<=j.hi/(2*N*group);k++)index[k].push_back(i);
    }
    #pragma omp parallel
    {
        assert(fegetround()==FE_TONEAREST);
        vector<unsigned char> flags(N);
        vector<D> qs;
        qs.reserve(N/4);
        vector<int> active;
        #pragma omp for schedule(dynamic,2)
        for(L start=1;start<=last;start+=2*N){
            L end=start+2*N-2;
            active.clear();
            for(int i:index[start/(2*N*group)])if(jobs[i].lo<=end && start<=jobs[i].hi)active.push_back(i);
            if(active.empty())continue;
            assert(start>17);
            copy(wheel.begin(),wheel.end(),flags.begin());
            for(auto it=primes.begin()+6;it!=primes.end();++it){
                L p=L(*it);
                if(p*p>end)break;
                L v=max(p*p,(start+p-1)/p*p);
                if(v%2==0)v+=p;
                for(L k=(v-start)/2;k<N;k+=p)flags[k]=0;
            }
            qs.clear();
            for(L k=0;k<N;k++)if(flags[k])qs.push_back(start+2*k);
            if(qs.empty())continue;
            for(L i:active){
                auto& j=jobs[i];
                auto u=lower_bound(qs.begin(),qs.end(),j.lo),v=upper_bound(u,qs.end(),j.hi);
                scan(j,qs.data()+(u-qs.begin()),qs.data()+(v-qs.begin()));
            }
        }
        #pragma omp critical(stats)
        sum.add(total);
        total=Stats{};
    }
}
#ifndef PLANTED
int main(int argc,char**argv){
    assert(argc==2&&fegetround()==FE_TONEAREST);
#if defined(WHEEL23) || defined(FINAL3)
    e=atol(argv[1]);assert(e==11);
    for(unsigned long i=0;i<period;++i){
        unsigned long t=0;
        while(gcd(period+i-t,period)!=1)t+=2;
        assert(t<256);
        gap[i]=t;
    }
#else
    e=atol(argv[1]);assert(e==7||e==11);
#endif
    init();
    assert(L(primes[6])==19 && primes.back()>1000000);
#ifdef SQUARE3
    visit({9,13,13,9,13,{},5},rank_count-1);
#elif defined(FINAL3)
    // Continue the two retained five-base rows at excess eleven.
    for(int row=0;row<2;row++){
        State z{9,13,13,9,13,{},45};
        auto take=[&](L p,int a,bool fixed){
            Z u;mpz_ui_pow_ui(u.get_mpz_t(),p,a);
            Z w=p*u,J=(w-1)/(p-1);
            z.m*=u;z.s*=J;
            if(fixed){z.f*=J;z.g*=u;z.h*=J;}
            else{z.g*=p-1;z.h*=p;z.live.push_back({p,w});}
        };
        take(5,row?6:10,row);
        take(19,6,false);
        take(41,row?8:2,!row);
        take(43,4,false);
        visit(z,3);
    }
    L deferred=0;
#else
    visit({9,13,3,2,1,{{3,27}},5},rank_count-1);
#endif
    Stats sum;
    cout<<"excess "<<e<<(rank_count==8?" sixth prime batches ":" fifth prime batches ")<<pending.size()<<endl;
#if defined(WHEEL23) || defined(FINAL3)
    #pragma omp parallel num_threads(min(omp_get_max_threads(),4))
#else
    #pragma omp parallel
#endif
    {
        assert(fegetround()==FE_TONEAREST);
        #pragma omp for schedule(dynamic,1)
        for(L i=0;i<L(pending.size());i++){
            auto& job=pending[i];
#ifdef FINAL3
            for(L k=job.second.first;k<job.second.second;k++){
                if(L(primes[k])==758767 && job.first.m%78125!=0){
                    #pragma omp atomic
                    ++deferred;
                }else add(job.first,L(primes[k]),3);
            }
#else
            for(L k=job.second.first;k<job.second.second;k++)add(job.first,L(primes[k]),3);
#endif
        }
        #pragma omp critical(stats)
        sum.add(total);
        total=Stats{};
    }
#ifdef FINAL3
    assert(deferred==1);
    cout<<"deferred second row p6 758767"<<endl;
#endif
    cout<<"segmented jobs "<<jobs.size()<<endl;
    sum.report();
    large(sum);
    sum.report();
}
#endif
