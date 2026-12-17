#include <algorithm>
#include <fstream>
#include <map>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
#ifdef NDEBUG
#error Assertions are required to verify the certificate
#endif
using namespace std;
using u=uint32_t;
using U=uint64_t;

u mul(u a,u b,u p) {return (U)a*b%p;}
u power(u a,u e,u p) {
    u t=1;
    while(e) {if(e&1)t=mul(t,a,p);a=mul(a,a,p);e>>=1;}
    return t;
}
bool prime(u q) {
    if(q<2)return false;
    for (u d=2;d<=q/d;++d)if(q%d==0)return false;
    return true;
}
u primitive(u q) {
    u n=q-1;
    vector<u>fac;
    for(u d=2;d<=n/d;++d)if(n%d==0) {
        fac.push_back(d);
        while(n%d==0)n/=d;
    }
    if(n>1)fac.push_back(n);
    for (u g=2;g<q;++g) {
        bool ok=true;
        for(u d:fac) if(power(g,(q-1)/d,q)==1) {ok=false;break;}
        if(ok)return g;
    }
    abort();
}
// q is prime. Here ell denotes the order L, possibly a prime power.
// For x = g^i, logindex[x] = i mod L. The coefficient of frequency i
// sums (gx div q) / x over all x with that index in the prime field.
struct Gate {
    u q,ell,c,g;
    vector<u> logindex, coeff;
    Gate(u q,u ell,u c):q(q),ell(ell),c(c),g(primitive(q)),logindex(q),coeff(ell) {
        const u gi=power(g,q-2,q);
        u x=1,y=1;
        for(u i=0,j=0;i<q-1;i++) {
            logindex[x]=j;
            U z=(U)g*x;
            coeff[j]=(coeff[j]+(z/q)*y)%q;
            x=z%q;
            y=mul(y,gi,q);
            if(++j==ell)j=0;
        }
        assert(x==1&&y==1);
    }
    vector<u> apply(const vector<u>& in) {
        constexpr u B=16;
        struct alignas(64) Block {u a[B];};
        vector<Block> tab(ell);
        vector<u> out;
        assert(gcd(c,ell)==1);
        u cinv=1;while(mul(cinv,c,ell)!=1)++cinv;
        assert(mul(cinv,c,ell)==1);
        u gen=power(g,(q-1)/ell,q);
        assert(q<100000000 && ell<=100000);
        for(u t=0;t<in.size();t+=B) {
            u n=min(B,(u)in.size()-t);
            for(u a=0;a<n;++a) {
                u b=power(gen,mul(in[t+a],cinv,ell),q);
                for(u h=0,x=1;h<ell;++h,x=mul(x,b,q))tab[h].a[a]=x;
            }
            // For each frequency, simultaneously test i and q-i.
            alignas(64) u s[B]={},no[B]={};
            for(u i=1;i<=q/2;i++) {
                const Block& row=tab[logindex[i]];
                #pragma omp simd
                for(u a=0;a<B;++a) {
                    u x=row.a[a],v=s[a]+x;
                    no[a]|=(s[a]==x);
                    s[a]=(v>=q?v-q:v);
                    no[a]|=(s[a]+x==q);
                }
            }
            for(u a=0;a<n;++a) if(no[a])out.push_back(in[t+a]);else {
                U total=0;
                // At most 512 summands below 10^16 before reduction.
                for(u h=0;h<ell;++h){
                    total+=(U)tab[h].a[a]*coeff[h];
                    if((h&511)==511)total%=q;
                }
                if(total%q==0)out.push_back(in[t+a]);
            }
        }
        return out;
    }
};

struct Step {u p,P,L;vector<u> cofactors;};
bool divides_known(u c,const vector<u>& known) {
    for(u d:known)c/=gcd(c,d);
    return c==1;
}
// Start from 2 | k, proving the small auxiliary divisors in order.
vector<u> initial() {
    vector<u> known(201,1);
    known[2]=2;
    vector<Step> seed={
#include "seed.inc"
    };
    u calls=0;
    for(auto [p,P,L,cs]:seed) {
        assert(p<=200 && prime(p) && P==p*known[p]);
        u r=L;
        while(r>1 && r%p==0)r/=p;
        assert(L>=p&&r==1&&L<=200&&P<=1000);
        vector<u>left;
        for(u i=1;i<L;++i)if(i%p)left.push_back(i);
        for(u c:cs) {
            assert(c<=1000 && c%p && divides_known(c,known));
            u q=c*L*known[p]+1;
            assert(prime(q)&&q<=150000);
            left=Gate(q,L,c).apply(left); ++calls;
        }
        assert(left.empty());
        known[p]=P;
    }
    for(u i=1;i<=200;i++)assert(divides_known(i,known));
    cout<<"Seed steps "<<seed.size()<<", helper calls "<<calls<<endl;
    return known;
}
// Once all c in the common list divide k, the prime-power chains can
// be tested independently. The result assumes P/p divides k at each step.
void force_all() {
    const auto known=initial();
    vector<u>cs;
    for(u c=1;c<=1000;c++)if(divides_known(c,known))cs.push_back(c);
    vector<pair<u,u>> jobs;
    for(u p=2;p<=5000;++p) if(prime(p)) {
        for(U P=p;P<=5000;P*=p)if(P>200)jobs.emplace_back(p,P);
    }
    U pairs=0,work=0;
    u highest=0;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:pairs,work) reduction(max:highest)
    for(u i=0;i<jobs.size();i++) {
        auto [p,P]=jobs[i];
        u L=(p==2?16:p==3?9:p);
        vector<u>left;
        for(u j=1;j<L;++j)if(j%p)left.push_back(j);
        for(u c:cs) {
            if(left.empty())break;
            if(c%p==0)continue;
            u q=1+c*(P/p)*L;
            if(q>=10000000||!prime(q)) continue;
            work+=U(q/2)*left.size();
            pairs++;
            highest=max(q,highest);
            left=Gate(q,L,c).apply(left);
        }
        assert(left.empty());
    }
    cout<<"Further prime powers "<<jobs.size()<<", helper calls "<<pairs
        <<", largest prime "<<highest<<", paired tests "<<work<<endl;
}

// Fixed prime moduli fit 32 bits even after adding two residues.
constexpr u Q1=998244353,Q2=1004535809;
template<u p>
void ntt(vector<u>&a,bool inverse) {
    u n=a.size();
    for(u i=1,j=0;i<n;i++){
        u m=n/2;
        while(j&m) {j^=m;m>>=1;}
        j|=m;
        if(i<j)swap(a[i],a[j]);
    }
    vector<u> roots(n/2);
    u z=power(3,(p-1)/n,p);
    if(inverse)z=power(z,p-2,p);
    roots[0]=1;
    for(u j=1;j<n/2;j++)roots[j]=mul(roots[j-1],z,p);
    for(u k=1;k<n;k*=2){
        for(u i=0;i<n;i+=2*k)
            for(u j=0,r=0;j<k;j++,r+=n/(2*k)) {
                u a0=a[i+j],a1=mul(a[i+j+k],roots[r],p);
                u s=a0+a1,d=a0+p-a1;
                a[i+j]=(s>=p?s-p:s);
                a[i+j+k]=(d>=p?d-p:d);
            }
    }
    if(inverse) {
        u ni=power(n,p-2,p);
        for(u &v:a)v=mul(v,ni,p);
    }
}
template<u p>
vector<u> conv(vector<u> A, vector<u> B) {
    ntt<p>(A,0); ntt<p>(B,0);
    for(size_t i=0;i<A.size();i++)A[i]=mul(A[i],B[i],p);
    ntt<p>(A,1);
    return A;
}
vector<u> roots(u q,u L) {
    Gate t(q,L,1);
    const u z=power(t.g,(q-1)/(2*L),q), iz=power(z,q-2,q);
    assert(power(z,L,q)==q-1);
    u n=1;
    while(n<2*L)n*=2;
    assert(n<=(1<<21) && U(q-1)*(q-1)<U(Q1)*Q2/L);
    vector<u>A(n),B(n);
    B[0]=1; A[0]=t.coeff[0];
    u d=1,e=1,h=z,k=iz,hinc=mul(z,z,q),kinc=mul(iz,iz,q);
    for (u j=1;j<L;++j) {
        d=mul(d,h,q); e=mul(e,k,q);
        h=mul(h,hinc,q);k=mul(k,kinc,q);
        A[j]=mul(t.coeff[j],d,q);
        B[j]=B[n-j]=e;
    }
    auto a=conv<Q1>(A,B),b=conv<Q2>(A,B);
    vector<u> out;
    const u inv=power(Q1,Q2-2,Q2);
    for(u j=1;j<L;++j) {
        U total=a[j]+U(Q1)*mul(b[j]+Q2-a[j],inv,Q2);
        assert(total<=U(L)*(q-1)*(q-1));
        if(total%q==0)out.push_back(j);
    }
    return out;
}
u remfactor(u n,u cap) {
    u L=1;
    for(u d=2;d<=n/d;++d)if(n%d==0) {
        u z=1;
        do {
            z*=d;
            n/=d;
            if(z>cap)L*=d;
        }while(n%d==0);
    }
    if(n>cap)L*=n;
    return L;
}

// Independent direct checks against the transform on small fields.
void regress() {
    for(u q=5;q<=257;q+=2)if(prime(q)) {
        u g=primitive(q),L=(q-1)/2;
        vector<u> expected, inputs, acceptable;
        for(u a=1;a<L;a++) {
            u s=0,t=0;
            bool root=false;
            for(u i=1;i<q;i++) {
                u w=power(i,2*a,q);
                root|=s==w;
                s=(s+w)%q;
                t=(t+(g*i/q)*power(i,2*a-1,q))%q;
            }
            if(t==0)expected.push_back(a);
            inputs.push_back(a);
            if(t==0 || root)acceptable.push_back(a);
        }
        assert(roots(q,L)==expected);
        assert(Gate(q,L,1).apply(inputs)==acceptable);
    }
}
// For each transform zero, helper c gives q=1+cP. Here
// P is the first power of ell not dividing r, and P | (p-1).
void eliminate() {
    for(u q:{Q1,Q2})assert(prime(q) && power(3,(q-1)/2,q)==q-1);
    regress();
    cout<<"Direct checks through 257 passed"<<endl;
    vector<pair<u,u>> jobs;
    U cnt=0;
    u total=0;
    for (u p=3;p<=200000;p+=2)if(prime(p)) {
        ++total;
        u L=remfactor(p-1,5000);
        if(L>1) {
            assert((p-1)%(2*L)==0);
            jobs.emplace_back(p,L);
            cnt+=L-1;
        }
    }
    vector<vector<u>>rs(jobs.size());
    #pragma omp parallel for schedule(dynamic,1)
    for(u i=0;i<jobs.size();++i) {
        auto [p,L]=jobs[i];
        rs[i]=roots(p,L);
    }
    cout<<total<<" odd primes, "<<jobs.size()<<" transforms, "<<cnt<<" nonzero indices"<<endl;
    ifstream fin("helpers.txt");
    assert(fin);
    vector<pair<u,u>> qs;
    u count=0,largest=0;
    for(u i=0;i<jobs.size();++i) {
        auto [p,L]=jobs[i];
        if(!rs[i].empty())++count;
        for(u a:rs[i]) {
            u r=a*((p-1)/L);
            u pp,rr,c;
            fin>>pp>>rr>>c;
            assert(fin && p==pp && r==rr && c>=1 && c<=5000);
            u ell=2;
            while(L%ell!=0)ell++;
            u P=ell,s=r;
            while(s%ell==0){P*=ell;s/=ell;}
            assert(prime(ell) && (p-1)%P==0 && c%ell);
            u q=c*P+1;
            assert(q<100000000 && prime(q));
            largest=max(largest,q);
            assert(Gate(q,ell,c).apply({s%ell}).empty());
            qs.emplace_back(p,r);
        }
    }
    fin>>ws;
    assert(fin.eof());
    cout<<qs.size()<<" residual pairs over "<<count<<" primes excluded, largest helper "<<largest<<endl;
}
int main() {
    force_all();
    eliminate();
    cout<<"Verified lcm(1,...,5000) | k and gcd(m,200000!) = 1"<<endl;
}
