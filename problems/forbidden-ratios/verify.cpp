// Exact transform adapted from the Open Conjectures Erdos-Moser verifier.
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
    assert(L==(q-1)/2);
    const u g=primitive(q), gi=power(g,q-2,q);
    vector<u> coeff(L);
    u x=1,y=1;
    for(u i=0;i<q-1;i++){
        U z=U(g)*x;
        coeff[i%L]=(coeff[i%L]+(z/q)*y)%q;
        x=z%q;
        y=mul(y,gi,q);
    }
    assert(x==1 && y==1);
    const u z=power(g,(q-1)/(2*L),q), iz=power(z,q-2,q);
    assert(power(z,L,q)==q-1);
    u n=1;
    while(n<2*L)n*=2;
    assert(n<=(1<<21) && U(q-1)*(q-1)<U(Q1)*Q2/L);
    vector<u>A(n),B(n);
    B[0]=1; A[0]=coeff[0];
    u d=1,e=1,h=z,k=iz,hinc=mul(z,z,q),kinc=mul(iz,iz,q);
    for (u j=1;j<L;++j) {
        d=mul(d,h,q); e=mul(e,k,q);
        h=mul(h,hinc,q);k=mul(k,kinc,q);
        A[j]=mul(coeff[j],d,q);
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
// Direct evaluation at all residues, with powers generated in primitive-root order.
bool helpful(u a, u q, u r) {
    assert(q>=5 && prime(q) && q<30000000 && a%q);
    assert(2<=r && r<=q-3 && !(r&1));
    u g=primitive(q),t=power(g,r,q),h=power(g,r-1,q);
    vector<u> tab(q);
    u j=1,v=1,w=1,T=0;
    for(u i=1;i<q;i++) {
        tab[j]=v;
        U z=U(g)*j;
        T=(T+(z/q)*w)%q;
        j=z%q;
        v=mul(v,t,q);
        w=mul(w,h,q);
    }
    assert(j==1 && w==1 && v==1);
    if(!T)return false;
    u sum=0;
    for(j=1;j<q;j++) {
        if(mul(sum,a,q)==tab[j])return false;
        sum+=tab[j];
        if(sum>=q)sum-=q;
    }
    return true;
}

struct Leaf {u a,q,r;};
vector<Leaf> leaves;
u splits=0, depth=0, largest=0;
U max_modulus=0, work=0;
// Each negative token -b introduces b subtrees. Each positive token
// terminates the current branch with a prime witness.
void read_tree(istream& in,u a,U L,U r,u level) {
    assert(r<L && level<=32 && L<(U(1)<<60));
    max_modulus=max(max_modulus,L); depth=max(depth,level);
    int token=0;
    in>>token;
    assert(in && token>=-100 && token<30000000);
    if(token<0) {
        u b=-token;
        assert(b>=2 && L<(U(1)<<60)/b);
        splits++;
        for(u j=0;j<b;j++)read_tree(in,a,L*b,r+L*j,level+1);
    } else {
        u q=token;
        assert(q>=5 && L%(q-1)==0);
        u t=r%(q-1);
        leaves.push_back({a,q,t});
        largest=max(largest,q);
        work+=q-1;
    }
}

void direct_checks() {
    for(u q=5;q<=257;q+=2)if(prime(q)){
        u g=primitive(q);
        vector<u> expected;
        for(u r=2;r<q-1;r+=2) {
            u T=0; bool bad=false;
            U s=0;
            for(u i=1;i<q;i++) {
                T=(T+U(g*i/q)*power(i,r-1,q))%q;
                u z=power(i,r,q);
                bad|=((q+1)*s%q==z);
                s+=z;
            }
            if(!T)expected.push_back(r/2);
            assert(helpful(q+1,q,r)==(!bad && T!=0));
        }
        assert(roots(q,(q-1)/2)==expected);
    }
}

int main() {
    constexpr u limit=100000;
    for(u q:{Q1,Q2})assert(prime(q) && power(3,(q-1)/2,q)==q-1);
    direct_checks();
    cout<<"Direct tests through 257 passed"<<endl;
    vector<vector<u>> irr(limit+1);
    vector<u> ps;
    for(u p=5;p<=limit;p+=2)if(prime(p))ps.push_back(p);
    #pragma omp parallel for schedule(dynamic,1)
    for(u i=0;i<ps.size();i++){
        u p=ps[i];
        irr[p]=roots(p,(p-1)/2);
    }
    u count=0,pairs=0;
    for(u p:ps) {
        count+=!irr[p].empty();
        pairs+=irr[p].size();
    }
    cout<<"Primes from 5: "<<ps.size()<<", irregular: "<<count<<", irregular pairs: "<<pairs<<endl;
    ifstream in("trees.txt");
    assert(in);
    u candidates=0, trees=0;
    for(u a=2;a<=limit;a++) {
        u p=0,b=a;
        for(u d=2;d<=b/d;d++)if(b%d==0){
            if(irr[d].empty()){b=0;break;}
            if(!p)p=d;
            while(b%d==0)b/=d;
        }
        if(!b || (b>1 && irr[b].empty()))continue;
        if(!p)p=b;
        ++candidates;
        assert(p>=5 && prime(p) && a%p==0 && !irr[p].empty());
        for(u i:irr[p]) {
            u aa,pp,r;
            in>>aa>>pp>>r;
            assert(in && aa==a && pp==p && r==2*i);
            read_tree(in,a,p-1,r,0);
            ++trees;
        }
    }
    in>>ws;
    assert(in.eof());
    cout<<"Candidate coefficients: "<<candidates<<", trees: "<<trees<<", splits: "<<splits
        <<", leaves: "<<leaves.size()<<endl;
    cout<<"Maximum depth: "<<depth<<", maximum modulus: "<<max_modulus
        <<", largest helper: "<<largest<<endl;
    #pragma omp parallel for schedule(dynamic,1)
    for(u i=0;i<leaves.size();i++){
        auto e=leaves[i];
        assert(helpful(e.a,e.q,e.r));
    }
    cout<<"Positions inspected at leaves: "<<work<<endl;
    assert(203340%6778==0 && 119220%6778==3994 && 119220%60==0);
    assert(lcm(6778,60)==203340 && helpful(6779,203341,119220));
    cout<<"Direct helper for 6779 passed"<<endl;
    cout<<"Coefficients 2 through "<<limit<<" excluded"<<endl;
}
