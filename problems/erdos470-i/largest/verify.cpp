// Exhaustive search for a minimal odd weird number.  C++17 and GMP.
// All bounds are exact.  A failed check, including a resource limit,
// is an unsuccessful run.  See main.tex for the proof of coverage.
#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <gmpxx.h>
#ifdef NDEBUG
#error Assertions are part of the proof.
#endif
using namespace std;
using Z = mpz_class;
using L = long;
using V = vector<L>;
static_assert(sizeof(L) >= 8);
struct Base { L p; Z z; bool open; };  // z is the least allowed power
using List = vector<Base>;
struct Cert { L B=0, G=0; V holes; };

L ceiling, extra, mode;
V primes;
vector<Z> top, bot;
L nodes, seeds, direct, closed, ranges, dropped, maxB;
Z maxq=0;

V divisors(const List &a, int omit=-1) {
    // Called only for products <= 10^14.
    V v{1};
    for(int i=0;i<(int)a.size();i++) if(i!=omit) {
        const auto &b=a[i];
        size_t k=v.size();
        for(L u=1;u<b.z;) {
            u*=b.p;
            for(size_t j=0;j<k;j++) v.push_back(v[j]*u);
        }
    }
    sort(v.begin(),v.end());
    return v;
}
L gap(const V &v) {
    L sum=0, g=0;
    for(L x:v) if(x<v.back()) { g=max(g,x-sum); sum+=x; }
    return g;
}

// Exact prefix subset sums followed by interval extension. In mode 1
// use another starting length and a direct scan of the central interval.
L interval(const V &v,Z &bits) {
    L w=0, B=-1;
    bits=1;
    for(L x:v) if(x<v.back()) {
        if(B>=0) {
            if(x>w-2*B+1) return -1;
        } else {
            if(w+x>500000) return -1;
            bits|=bits<<x;
            if(w+x>=(mode?1500:1000) && mpz_tstbit(bits.get_mpz_t(),(w+x)/2)) {
                L half=(w+x)/2;
                if(mode) {
                    B=half;
                    while(B>0 && mpz_tstbit(bits.get_mpz_t(),B-1)) --B;
                } else {
                    Z lost=(~bits)&((Z(1)<<half)-1);
                    B=lost==0?0:mpz_sizeinbase(lost.get_mpz_t(),2);
                }
            }
        }
        w+=x;
    }
    return B;
}
Cert certificate(const List &a,const Z &m,const Z &s) {
    if(a.size()<3 || 2*s<=3*m || m>100000000000000L) return {};
    L n=m.get_si();
    auto v=divisors(a);
    Z bits;
    L B=interval(v,bits), G=gap(v), T=s.get_si()-n-2*B+1;
    if(B<1 || B>5000 || 2*T<n || T<ceiling*G) return {};
    for(int i=0;i<(int)a.size();i++) if(a[i].open) {
        L p=a[i].p, z=a[i].z.get_si(), A=n/z;
        Z f=(p*a[i].z-1)/(p-1), R=s/f-A;
        if((p==3?5:3)*R<A || 2*R*p<A) return {};
        if(p*a[i].z*gap(divisors(a,i))>T) return {};
    }
    Cert c{B,G,{}};
    for(L e=1;e<B;e++) if(!mpz_tstbit(bits.get_mpz_t(),e)) c.holes.push_back(e);
    ++seeds; maxB=max(maxB,B);
    return c;
}

void represent(const List &a,const Z &m,const Z &e) {
    ++direct;
    assert(0<e && e<m);
    Z bits=1;
    if(e>100000) {
        vector<Z> v{1};
        for(const auto &b:a) {
            size_t k=v.size();
            for(Z u=b.p;u<=b.z;u*=b.p)
                for(size_t j=0;j<k;j++) v.push_back(v[j]*u);
        }
        sort(v.begin(),v.end());
        Z w=0;
        L B=-1;
        for(const auto &x:v) if(x<m) {
            if(B>=0) {
                if(x>w-2*B+1) break;
            } else {
                if(w+x>500000) break;
                bits|=bits<<x.get_ui();
                Z sum=w+x;
                L half=sum.get_si()/2;
                if(sum>=1000 && mpz_tstbit(bits.get_mpz_t(),half)) {
                    Z lost=(~bits)&((Z(1)<<half)-1);
                    B=lost==0?0:mpz_sizeinbase(lost.get_mpz_t(),2);
                }
            }
            w+=x;
            if(B>=0 && e>=B && e<=w-B) return;
        }
    } else {
        for(L j=1;j<=e;j+=2) if(mpz_divisible_ui_p(m.get_mpz_t(),j)) {
            bits|=bits<<j;
            if(mpz_tstbit(bits.get_mpz_t(),e.get_si())) return;
        }
    }
    cerr<<"Unresolved endpoint "<<m<<" excess "<<e<<endl;
    abort();
}

bool possible(const Cert &c,const Z &m,const Z &F,const Z &h,const Z &g,
              bool small_remain,int left) {
    Z f=gcd(m,F);
    // If extension fails at a future large prime, the prefix immediately
    // before that prime has small positive deficiency divisible by f.
    if(left && f<=4*left*c.G &&
       (small_remain || left>1 || (2*g-h)*m<=4*c.G*g)) return true;
    for(L e:c.holes) {
        if(f>e || e%f.get_si()) continue;
        if(e==2) return true;
        if(e%2 && mpz_even_p(F.get_mpz_t())) continue;
        if(e%4!=2 && mpz_divisible_ui_p(F.get_mpz_t(),4)) continue;
        if(!mode && e%2) {
            Z u=F, v;
            while((v=gcd(u,e))!=1) u/=v;
            if(mpz_si_kronecker(-2*e,u.get_mpz_t())<0) continue;
        }
        Z bits=1;
        for(L j=1;j<=e;j+=2) if(mpz_divisible_ui_p(m.get_mpz_t(),j)) bits|=bits<<j;
        if(!mpz_tstbit(bits.get_mpz_t(),e)) return true;
    }
    return false;
}
bool candidate(L q) {
    // A composite passing the filter only adds extra branches.
    Z z=q;
    if(!mode) return mpz_probab_prime_p(z.get_mpz_t(),10)!=0;
    Z base=2, exp=q-1, r;
    mpz_powm(r.get_mpz_t(),base.get_mpz_t(),exp.get_mpz_t(),z.get_mpz_t());
    return r==1;
}

// i = first available small prime index, left = large bases still required.
// m,s = minimum product and its divisor sum. h/g = upper abundancy of
// the chosen bases. F = product of all fixed geometric sums.
void visit(List &a,int i,const Z &m,const Z &s,const Z &h,const Z &g,
           const Z &F,const Cert* inherited,int left) {
    ++nodes;
    Z d=2*m-s;
    if(d<=0) {
        if(!left && d<0 && (!inherited || (-d<inherited->B &&
            find(inherited->holes.begin(),inherited->holes.end(),-d)!=inherited->holes.end())))
            represent(a,m,-d);
        return;
    }
    int end=primes.size();
    L X=left?ceiling+1:1, Y=left?ceiling:1;
    if(left==2) { X*=X; Y*=Y; }
    if(h*top[i]*X<=2*g*bot[i]*Y) return;
    Cert local;
    const Cert *c=inherited;
    if(!c) {
        local=certificate(a,m,s);
        if(local.B) c=&local;
    }
    if(c && !possible(*c,m,F,h,g,i<end,left)) { ++closed; return; }

    int sel=-1;
    Z key=0;
    for(int j=0;j<(int)a.size();j++) if(a[j].open) {
        const auto &b=a[j];
        if(sel<0 || b.p*b.z<key) { key=b.p*b.z; sel=j; }
    }
    Z D=2*g-h, upper=0, lower=0;
    // Exact upper index 2 is impossible on a deficient prime path.
    if(D==0) return;
    bool tail=left && i==end;
    if(tail && D>0) {
        upper=(2*g*left-1)/D;
        lower=ceiling+1;
        if(!a.empty() && lower<=a.back().p) lower=a.back().p+1;
        if(left>1) {
            Z lo=s/d+1;
            if(lo>lower) lower=lo;
        } else if(c && upper*c->G<=s-m-2*c->B+1) {
            Z lo=(s-c->B)/d+1;
            if(lo>lower) lower=lo;
        }
        if(lower>upper) return;
    }
    // Every split is disjoint and exhaustive.
    if(sel>=0 && (D<=0 || (tail ?
        (left==1 ? (upper-lower>(mode?6:3) && key<32*upper*upper) : key<4*upper)
        : i==end || key<(mode?5:3)*primes[i]))) {
        auto b=a[sel]; L p=b.p;
        Z t=(p*b.z-1)/(p-1);
        a[sel].open=false;
        visit(a,i,m,s,(h/p)*t,(g/(p-1))*b.z,F*t,c,left);
        a[sel].open=true; a[sel].z*=p;
        Z news=s+(s/t)*a[sel].z;
        visit(a,i,m*p,news,h,g,F,c,left);
        a[sel]=b;
        return;
    }
    assert(D>0);
    if(tail) {
        ++ranges;
        if(upper>maxq) maxq=upper;
        assert(upper-lower<=1000000000L && upper<=1000000000000000000L);
        for(L q=lower.get_si()|1;q<=upper;q+=2) if(candidate(q)) {
            const Cert *next=c;
            if(c && Z(q)*c->G>s-m-2*c->B+1) { ++dropped; next=nullptr; }
            a.push_back({q,Z(q),true});
            visit(a,i,m*q,s*(q+1),h*q,g*(q-1),F,next,left-1);
            a.pop_back();
        }
        return;
    }
    if(left) visit(a,end,m,s,h,g,F,c,left);
    for(;i<end;i++) {
        if(h*top[i]*X<=2*g*bot[i]*Y) break;
        L q=primes[i];
        a.push_back({q,Z(q),true});
        visit(a,i+1,m*q,s*(q+1),h*q,g*(q-1),F,c,left);
        a.pop_back();
    }
}
int main(int argc,char **argv) {
    assert(argc==4);
    ceiling=atol(argv[1]); extra=atol(argv[2]); mode=atol(argv[3]);
    assert(ceiling>=3 && ceiling<=100 && extra>=0 && extra<=2 && (mode==0||mode==1));
    for(L p=3;p<=ceiling;p+=2) {
        bool ok=true;
        for(L j=3;j*j<=p;j+=2) if(p%j==0) ok=false;
        if(ok) primes.push_back(p);
    }
    top.resize(primes.size()+1); bot.resize(primes.size()+1);
    top.back()=bot.back()=1;
    for(int i=(int)primes.size()-1;i>=0;i--) {
        top[i]=top[i+1]*primes[i]; bot[i]=bot[i+1]*(primes[i]-1);
    }
    List a;
    visit(a,0,1,1,1,1,1,nullptr,extra);
    cout<<"ceiling "<<ceiling<<" extra "<<extra<<" mode "<<mode
        <<" nodes "<<nodes<<" seeds "<<seeds<<" maxB "<<maxB
        <<" mask_stops "<<closed<<" direct "<<direct<<" ranges "<<ranges
        <<" max_upper "<<maxq<<" dropped "<<dropped<<" unresolved 0"<<endl;
}
