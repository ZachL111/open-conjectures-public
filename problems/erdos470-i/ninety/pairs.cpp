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
constexpr W MESH=W(1)<<41;
struct Job {State t;L lo,hi;D A,B;W a,b;};
W scaled(const Z &s){
    Z v=s>>32;
    return (W(v.get_ui())<<32) + (s.get_ui()&0xffffffffUL);
}
vector<Job> jobs;
L e,n;
Z X;
L pp[8]={3};
ofstream boxes;
L ncensus=0;
bool direct=false,seven=false;
Z bad;
L cnt[9],tests,proposals,ranges,kept,largest,endpoints;
map<L,vector<Z>> table;
const L limit = 5000000;
vector<double> primes;
void init() {
    vector<char> marked(limit+1);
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
    if(e>0&&j%e==0)return false;
    const Z &a=j;
    if(mpz_si_kronecker(-2*e,a.get_mpz_t())!=1)return false;
    if(gcd(a,t.m)!=1||gcd(a,bad)!=1)return false;
    return true;
}
void visit(const State &t,int r);
void add(const State &t,L q,int r){
    if(t.f%q==0)return;
    pp[8-r]=q;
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
#ifdef CONTROLS
L target;
bool seen;
#endif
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
#ifdef CONTROLS
    if(q==target)seen=true;
    return;
#endif
    if(q>limit) {Z v=q; if(!mpz_probab_prime_p(v.get_mpz_t(),8))return;}
    add(t,q,2);
}
// B is above beta=2g/(2g-h), A below alpha=2m/(2m-s).
// At q>B, the upper R=B(q-1)/(q-B) drops by at most
// 4 B^2 (B-A+1/q)/(q-B)^2 + 16/q to any possible r,
// since q<=2B. The vector test below only discards digits after
// inflating this bound and the rounding margin.
void scan(const Job &j,const D *p,const D *end){
    tests+=end-p;
    for(;p!=end&&*p<=j.B+2;++p)candidate(j,*p);
    const D A=j.A,B=j.B;
    while(end-p>=8){
        D q=*p,u=q-B;
        D width=4.01*B*B*((B-A)+1/q)/(u*u)+16.1/q;
        D maxR=B*(q-1)/u;
        D error=0x1p-48*(maxR+1);
        D margin=1.001*width+8*error;
        // Choose batch end at the next 50 percent increase of the distance to B.
        auto stop=upper_bound(p,end,B+u*1.5);
        if(stop-p<8)stop=p+8;
        D shift=2*error;
        auto bv=_mm512_set1_pd(B),mv=_mm512_set1_pd(margin),one=_mm512_set1_pd(1),sv=_mm512_set1_pd(shift);
        for(;stop-p>=8;p+=8) {
            __m512d x=_mm512_loadu_pd(p);
            __m512d top=_mm512_mul_pd(bv,_mm512_sub_pd(x,one));
            __m512d R=_mm512_add_pd(sv,_mm512_div_pd(top,_mm512_sub_pd(x,bv)));
            __m512d fl=_mm512_floor_pd(R);
            unsigned mask=_mm512_cmp_pd_mask(_mm512_sub_pd(R,fl),mv,_CMP_LE_OQ);
            while(mask){int i=__builtin_ctz(mask);mask&=mask-1;candidate(j,L(p[i]));}
        }
    }
    while(p!=end)candidate(j,L(*p++));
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
    if(!r){assert(e!=-1||d!=1);if(dd>=0)return;}
    else if(dd>0) {
        hi=(2*g*r-1)/dd;
        if(hi<pl)return;
        lo=s/d+1;
        if(lo<pl)lo=pl;
        if(lo>hi)return;
        if(r==1 && s+hi*(s-hi*d)>e)return;
    }
    if(n){
        Z a=pl;
        if(lo>a)a=lo;
        Z b;
        mpz_pow_ui(b.get_mpz_t(),a.get_mpz_t(),2*r);
        if(m*b>X)return;
    }
    bool big=!direct&&r==3&&(dd<=0||hi>10000);
    if(!live.empty()){
        size_t i=0;
        for(size_t a=1;a<live.size();a++)if(live[a].w<live[i].w)i=a;
        auto &[p,w]=live[i];
        if(big || dd<=0 || (r==1 && hi>lo+2) || (r>1 && w*d<20*m) || (r==2 && w*d*d*d<2*m*m*m)) {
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
    if(big){
        assert(live.empty());
        ++ncensus;
        for(int i=2;i<5;i++)boxes<<pp[i]<<" ";
        boxes<<m<<" "<<s<<" "<<a<<" "<<b<<'\n';
        return;
    }
    if(r==2){
        ++ranges;
        largest=max(largest,b);
        Z M=Z(1)<<48;
        Z al=2*m*M/d,be=2*g*M/dd+1;
        // GMP converts positive integers toward zero, by truncation.
        D A=ldexp(al.get_d(),-48),B=nextafter(ldexp(be.get_d(),-48),INFINITY);
        Job j{t,a,b,A,B,scaled(al>>7),scaled((be>>7)+1)};
        if(b<=limit) {
            scan(j,primes.data()+(lower_bound(primes.begin(),primes.end(),a)-primes.begin()),primes.data()+(upper_bound(primes.begin(),primes.end(),b)-primes.begin()));
        } else jobs.push_back(move(j));
        return;
    }
    assert(b<=limit);
    for(auto it=lower_bound(primes.begin(),primes.end(),a);it!=primes.end()&&*it<=b;++it) {
        L q=*it;
        if(seven){
            if(r==6&&q!=5)continue;
            if(e==-1){
                if(r==5&&q!=17&&q!=19)continue;
            }else if(r==5&&(q==13||q<(e==7?11:17)))continue;
        }else{
            if(r==7&&q!=5)continue;
            if(r==6&&(q==13||q>19||q<(e==7?11:17)))continue;
        }
        add(t,q,r);
    }
}
void report(ostream &out){
    out<<"E "<<e<<" nodes";
    for(L n:cnt)out<<" "<<n;
    out<<" pair_ranges "<<ranges<<" max_upper "<<largest<<" q_scans "<<tests<<" proposed "<<proposals<<" exact "<<kept<<" terminal "<<endpoints<<endl;
}
void large();
#ifndef CONTROLS
int main(int argc,char**argv){
    assert(argc>=2&&fegetround()==FE_TONEAREST);
    assert(argc==3||argc==4);
    e=atol(argv[1]);assert(e==-1||e==7||e==11);
    n=atol(argv[2]);assert(n>=0&&(e!=-1||n==0));
    mpz_ui_pow_ui(X.get_mpz_t(),10,n);
    init();
    if(n==0){
        seven=direct=true;
        visit({9,13,3,2,1,{{3,27}},5},6);
    }else if(argc==3){
        boxes.open("boxes"+to_string(e));
        assert(boxes);
        visit({43046721,64570081,3,2,1,{{3,129140163}},5},7);
        boxes.close();
        assert(boxes);
    }else{
        direct=true;
        ifstream in(argv[3]);
        assert(in);
        L p,q,r,a,b;Z m,s;
        while(in>>p>>q>>r>>m>>s>>a>>b){
            ++ncensus;
            visit({m,s,s,m,s,{},r+2},3);
        }
        assert(in.eof());
    }
    large();
    report(cout);
    cout<<"height "<<n<<" boxes "<<ncensus<<endl;
}
#endif
void large() {
    sort(jobs.begin(),jobs.end(),[](const Job &x,const Job &y){return x.lo<y.lo;});
    const L size=15015*2;
    vector<unsigned char> wheel(size,1);
    for(L i=0;i<size;i++)if(gcd(Z(2*i+1),Z(15015))!=1)wheel[i]=0;
    vector<unsigned char> bits(size);
    vector<D> sieve(size);
    size_t front=0;

    for(L start=1;start<=largest;start+=2*size) {
        while(front<jobs.size()&&jobs[front].hi<start)front++;
        if(front==jobs.size())break;
        L end=start+2*size-2;
        if(jobs[front].lo>end)continue;
        assert(start>1000);
        copy(wheel.begin(),wheel.end(),bits.begin());
        for(auto p:primes) {
            L q=p;
            if(q<=13)continue;
            if(q*q>end||q>251)break;
            L t=max(q*q,((start+q-1)/q)*q);if(t%2==0)t+=q;
            for(L s=(t-start)/2;s<size;s+=q)bits[s]=0;
        }
        L k=0;
        for(L i=0;i<size;i++){sieve[k]=start+2*i;k+=bits[i];}
        for(auto it=jobs.begin()+front;it!=jobs.end()&&it->lo<=end;it++){
            if(it->hi<start)continue;
            D *begin=sieve.data(),*last=begin+k;
            if(it->lo>start)begin=lower_bound(begin,last,it->lo);
            if(it->hi<end)last=upper_bound(begin,last,it->hi);
            scan(*it,begin,last);
        }
    }
}
