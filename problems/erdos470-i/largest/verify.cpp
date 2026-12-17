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
// Extra checks at 31. 1 and 4 handle the initial split, 2 and 3 start at support A.
int part=0;
L nodes, seeds, direct, closed, ranges, dropped, maxB;
Z maxq=0;

V divisors(const List &a, int omit=-1) {
    // Called only for products <= 10^18.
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
    if(a.size()<3 || 2*s<=3*m || m>1000000000000000000L) return {};
    L n=m.get_si();
    auto v=divisors(a);
    Z bits;
    L B=interval(v,bits), G=gap(v), T=s.get_si()-n-2*B+1;
    if(B<1 || B>5000 || 2*T<n || G>T/ceiling) return {};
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
            assert(k<=300000);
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
    if((part==1 || part==4) && a.size()==1 && (a[0].p==3)!=(part==1)) return;
    if(part==4 && left==2 && a.size()==8 && a[0].p==5 && a[1].p==7 && a[2].p==11 &&
       a[3].p==13 && a[4].p==17 && a[5].p==19 && a[6].p==29 && a[7].p==31 &&
       !a[0].open && a[0].z==5 && !a[2].open && a[2].z==14641 &&
       !a[4].open && a[4].z==289 && !a[7].open && a[7].z==31 &&
       s<2*m && s>=100000*(2*m-s)) return;
    if(part==1 && left==2 && a.size()==6 && a[0].p==3 && a[1].p==11 &&
       a[2].p==13 && a[3].p==23 && a[4].p==29 && a[5].p==31) return;
    if(part==3 && gcd(m,F)>1) return;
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
        // Compress a deficient product to a divisor with all exponents open.
        if(!local.B && a.size()>=4 && m>100000000L && 2*s>3*m && a.back().open && a.back().z==a.back().p && a.back().p<=ceiling){
           List comp;
           Z u=1,v=1;
           for(const auto &b:a) {
               L p=b.p;
               Z z=(p==3 && b.z>=9)?9:p;
               u*=z;v*=(p*z-1)/(p-1);
               if(u>1000000000000000000L)break;
               comp.push_back({p,z,true});
               if(2*v>3*u && comp.size()==a.size()){local=certificate(comp,u,v);}
           }
       }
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
        if(part==2 && left==2 && upper>100000) upper=100000;
        if(part==3 && left==2) {
            if(upper>803536)upper=803536;
            if(lower<=100000)lower=100001;
        }
        if(lower>upper) return;
    }
    // Every split is disjoint and exhaustive.
    if(sel>=0 && (D<=0 || (tail ?
        (left==1 ? (upper-lower>(mode?6:3) && key<32*upper*upper) : key<4*upper)
        : i==end || key<(mode?5:3)*primes[i]))) {
        auto b=a[sel]; L p=b.p;
        // If the first increment already realizes the target via the interval,
        // every further multiple is excluded as well.
        bool canGrow = true;
        if(c && left==0 && s*(p-1)>=(d*p+c->B)*(key-1)) canGrow=false;
        Z t=(p*b.z-1)/(p-1);
        a[sel].open=false;
        visit(a,i,m,s,(h/p)*t,(g/(p-1))*b.z,F*t,c,left);
        a[sel].open=true;
        if(!canGrow) return;
        a[sel].z*=p;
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
    assert(argc==4 || argc==5);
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
    if(argc==5) {
        part=atoi(argv[4]);
        assert(1<=part && part<=4 && ceiling==31 && extra==2);
    }
    if(part<2 || part==4) {
        visit(a,0,1,1,1,1,1,nullptr,extra);
    } else if(part==2) {
        Z m=1,s=1,h=1,g=1;
        for(L p:{3,11,13,23,29,31}) {
            a.push_back({p,p,true});m*=p;s*=p+1;h*=p;g*=p-1;
        }
        visit(a,primes.size(),m,s,h,g,1,nullptr,2);
    } else {
        Z m=1,s=1,h=1,g=1;
        for(auto b:List{{3,531441,true},{11,14641,false},{13,28561,true},
                        {23,279841,true},{29,707281,true},{31,887503681,true}}) {
            a.push_back(b); L p=b.p;
            m*=b.z;s*=(b.z*p-1)/(p-1);
            if(b.open){h*=p;g*=p-1;}else{h*=16105;g*=14641;}
        }
        List seed;for(auto b:a)seed.push_back({b.p,b.p,true});
        auto c=certificate(seed,Z(8870433),Z(15482880));
        assert(c.B==23 && c.G==7);
        visit(a,primes.size(),m,s,h,g,16105,&c,2);
    }
    if(part) cout<<"part "<<part<<" ";
    cout<<"ceiling "<<ceiling<<" extra "<<extra<<" mode "<<mode
        <<" nodes "<<nodes<<" seeds "<<seeds<<" maxB "<<maxB
        <<" mask_stops "<<closed<<" direct "<<direct<<" ranges "<<ranges
        <<" max_upper "<<maxq<<" dropped "<<dropped<<" unresolved 0"<<endl;
}
