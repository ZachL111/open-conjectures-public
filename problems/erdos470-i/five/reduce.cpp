// C++17, GMP, unsigned 128-bit integers. Assertions required.
#include <gmpxx.h>
#include <vector>
#include <map>
#include <iostream>
#include <fstream>
#include <algorithm>
#include <array>
#include <cassert>
#include <ctime>

#ifdef NDEBUG
#error Assertions required
#endif

using namespace std;
using Z = mpz_class;
using L = long;

static_assert(sizeof(L)>=8);
struct Open {Z p; Z w;};
using Set = vector<Open>;
// w is p^(a+1) for currently open exponent a.
struct State {Z m,s,h,g,f;Set live;L lo;};
using W=unsigned __int128;
constexpr W MESH=W(1)<<41;
struct Job {State t;W a,b;};
W scaled(const Z &s){
    Z v=s>>32;
    return (W(v.get_ui())<<32) + (s.get_ui()&0xffffffffUL);
}

L e;
using Prefix=array<L,5>;
Prefix chosen={3,0,0,0,0};
map<Prefix,pair<L,L>> reserved;
Z bad;
L cnt[9],tests,proposals,ranges,kept,largest,endpoints;
map<L,vector<Z>> table;
#ifdef TRACE
const L limit = 100000;
#else
const L limit = 170000000;
#endif
vector<unsigned> primes;
void init() {
    vector<bool> marked(limit+1);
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
        auto &v=table[p.get_si()]; if(binary_search(v.begin(),v.end(),w))return false;
    }
    // e prime absent, or e=15 and v3(sigma)=1, 5 absent
    if(e==15) {
        if(j%5==0||j%9==0||(t.f%3==0&&j%3==0))return false;
    }else if(j%e==0)return false;
    Z a=e==15&&j%3==0?Z(j/3):j;
    if(mpz_si_kronecker(-2*e,a.get_mpz_t())!=1)return false;
    if(gcd(a,t.m)!=1||gcd(a,bad)!=1)return false;
    return true;
}
void visit(const State &t,int r);
void add(const State &t,L q,int r){
    if(r>=4) chosen[8-r]=q;
    if(t.f%q==0)return;
    Z z=q; z*=q;
    if(r==1 && ((q+1)*t.s-z*(2*t.m-t.s))>e)return;
    if(q<10000 && r>=3){
        Z cap;mpz_ui_pow_ui(cap.get_mpz_t(),q,26);
        while(z<cap && !can(t,q,z*q,(q*z-1)/(q-1)))z*=q*q;
    }
    Set v=t.live;
    v.push_back({q,q*z});
    visit({t.m*z,t.s*((q*z-1)/(q-1)),t.h*q,t.g*(q-1),t.f,move(v),q+2},r-1);
}
void candidate(const Job &j,L q){
    ++proposals;
    W x=MESH*q;
    if(x>j.b) {
        W R=j.b*(q-1)/(x-j.b);
        if(R<=W(q))return;
        W lowDen=x-j.a+MESH/q+1;
        if(R<(W(1)<<40) && R*lowDen+16*(lowDen/q+1)<j.a*(q-1))return;
    }
    const auto &t=j.t;
    // Saturated upper and minimum lower bound for the final prime.
    Z den=2*t.g*(q-1)-t.h*q;
    if(den>0){
        Z r=(2*t.g*(q-1)-1)/den;
        if(r<=q)return;
        Z z=q;z*=q;
        Z S=t.s*((q*z-1)/(q-1)),D=2*t.m*z-S;
        if(D<=0 || S+r*(S-r*D)>e)return;
    }
    ++kept;
    if(q>limit) {Z v=q; if(!mpz_probab_prime_p(v.get_mpz_t(),8))return;}
    add(t,q,2);
}
void visit(const State &t,int r){
    ++cnt[r];
    auto &[m,s,h,g,f,live,pl]=t;
    Z d=2*m-s,dd=2*g-h;
    if(d<=0) {
        assert(r>0||d!=-e);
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
        ++endpoints;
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
    assert(hi<(Z(1)<<40));
    L a=lo.get_si(),b=hi.get_si();
    if(r==3 && b>50000) {
        auto &x=reserved[chosen];
#ifdef TRACE
        auto z=m;
        cout<<"BOX";
        for(auto p:chosen){
            int exp=0;
            while(z%p==0){exp++;z/=p;}
            bool open=false;for(auto &entry:live)if(entry.p==p)open=true;
            cout<<" "<<p<<"^"<<exp<<(open?"+":"");
        }
        assert(z==1);
        cout<<" "<<a<<" "<<b<<endl;
#endif
        if(!x.first||a<x.first)x.first=a;
        if(b>x.second)x.second=b;
        return;
    }
    if(r==2){
#ifdef TRACE
        return;
#endif
        ++ranges;
        largest=max(largest,b);
        assert(b<=limit);
        Z M=Z(1)<<41;
        Z al=2*m*M/d,be=2*g*M/dd+1;
        Job j{t,scaled(al),scaled(be)};
        auto start=lower_bound(primes.begin(),primes.end(),a);
        auto stop=upper_bound(start,primes.end(),b);
        tests+=stop-start;
        for(;start!=stop;++start)candidate(j,*start);
        return;
    }
    assert(b<=limit);
    for(auto it=lower_bound(primes.begin(),primes.end(),a);it!=primes.end()&&*it<=b;++it) {
        L q=*it;
        if(r==7&&q!=(e==5||e==15?7:5))continue;
        if(r==6&&q<(e==15?13:e==5?11:31))continue;
        add(t,q,r);
    }
}
void report(ostream &out){
    out<<"E "<<e<<" nodes";
    for(L n:cnt)out<<" "<<n;
    out<<" pair_ranges "<<ranges<<" max_upper "<<largest<<" q_scans "<<tests<<" proposed "<<proposals<<" exact "<<kept<<" terminal "<<endpoints<<endl;
}
int main(int argc,char**argv){
    assert(argc==2);
    e=atol(argv[1]);
    assert(e==7||e==11||e==15);
    init();
    visit({9,13,3,2,1,{{3,27}},5},7);
    report(cout);
    for(auto &[p,span]:reserved){
        cout<<"Prefix";
        for(auto q:p)cout<<" "<<q;
        cout<<" sixth "<<span.first<<" through "<<span.second<<endl;
    }
}
