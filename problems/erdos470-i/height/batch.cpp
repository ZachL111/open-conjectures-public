// Audit the prime witnesses and square roots, then check every lift.
// Compile with C++17 and GMP. Assertions must be enabled.
#include <gmpxx.h>
#include <map>
#include <set>
#include <vector>
#include <iostream>
#include <fstream>
#include <algorithm>
#include <cassert>
#ifdef NDEBUG
#error Assertions required
#endif
using namespace std;
using Z=mpz_class;
using L=long;
static_assert(sizeof(L)>=8);
L e,n,rows,rejected,crt,classes,lifts,active,hits,residual,big,probes;
map<pair<L,L>,vector<Z>> factors;
set<Z> proven;
vector<unsigned> primes;
Z cap,sieve,one=1;
Z powm(const Z &x,const Z &b,const Z &m) {
    Z y;assert(b>=0&&m>0);
    mpz_powm(y.get_mpz_t(),x.get_mpz_t(),b.get_mpz_t(),m.get_mpz_t());return y;
}
Z inv(const Z &x,const Z &m) {
    Z y;assert(mpz_invert(y.get_mpz_t(),x.get_mpz_t(),m.get_mpz_t()));return y;
}
Z power(const Z &p,L k) {
    Z t;assert(k>=0);mpz_pow_ui(t.get_mpz_t(),p.get_mpz_t(),k);return t;
}
bool isprime(const Z &v) {
    if(proven.count(v))return true;
    assert(v>=2&&v<=1000000000000L);
    L w=v.get_si();
    for(L p:primes){
        if(p*p>w)break;
        if(w%p==0)return false;
    }
    proven.insert(v);return true;
}
void init(){
    cap=power(10,n);
    sieve=1;
    const L limit=1000000;
    vector<bool> mark(limit+1);
    for(L p=2;p<=limit;p++)if(!mark[p]){
        if(p<3000)sieve*=p;
        primes.push_back(p);
        for(L j=p*p;j<=limit;j+=p)mark[j]=true;
    }
    ifstream in("cert.txt");
    assert(in);
    Z q,p,b;
    L k,a;
    while(in>>q>>k) {
        assert(q>2&&k>0);
        Z f=1;set<Z> seen;
        for(L i=0;i<k;i++){
            assert(in>>p>>a>>b);
            assert(p<q&&isprime(p)&&seen.insert(p).second&&a>=1);
            f*=power(p,a);
            assert((q-1)%f==0);
            assert(powm(b,q-1,q)==1&&gcd(powm(b,(q-1)/p,q)-1,q)==1);
        }
        assert(f*f>q);proven.insert(q);
    }
    assert(in.eof());
    ifstream mods("moduli.txt");
    assert(mods);
    L u;
    while(mods>>u>>a>>k){
        Z J=(power(u,a+1)-1)/(u-1);
        for(L i=0;i<k;i++){
            assert(mods>>p);assert(J%p==0&&isprime(p));
            factors[{u,a}].push_back(p);
        }
    }
    assert(mods.eof());
}
Z root(const Z &p,const Z &P){
    // Tonelli-Shanks followed by lifting, confirmed by direct squaring.
    Z x=(p-2*e%p)%p;
    Z q=p-1;L k=0;
    while(q%2==0){q/=2;++k;}
    Z z=2;
    while(mpz_jacobi(z.get_mpz_t(),p.get_mpz_t())!=-1)++z;
    Z c=powm(z,q,p),r=powm(x,(q+1)/2,p),t=powm(x,q,p);
    while(t!=1){
        Z a=t;L j=0;
        while(a!=1){a=(a*a)%p;assert(++j<k);}
        Z b=c;
        for(L i=0;i<k-j-1;i++)b=b*b%p;
        r=r*b%p;c=b*b%p;t=t*c%p;k=j;
    }
    for(Z u=p;u<P;u*=p){
        assert((r*r+2*e)%u==0);
        r-=u*((r*r+2*e)/u*inv(2*r,p)%p);
    }
    assert((r*r+2*e)%P==0);return r;
}
void test(const Z &x,const Z &m,const Z &s,L q) {
    ++hits;
    Z u=x;L b=0;
    while(u%q==0){u/=q;++b;}
    assert(b>0);
    if(u<=Z(q)*q)return;
    Z J=(power(q,2*b+1)-1)/(q-1);
    assert((2*m*x*x+e)%(s*J)!=0);
}
struct Task{Z x; L row;};
struct Param{Z m,s;L lo,hi;};
vector<Param> rowsData;
map<L,vector<Task>> groups;
void trial(const Z &m,const Z &s,L lo,L hi,const vector<Z> &xs){
    if(xs.empty())return;
    active+=xs.size();
    big=max(big,hi);
    assert(hi<1000000000000L);
    L i=rowsData.size();
    rowsData.push_back({m,s,lo,hi});
    L a=1;
    while(a*2<=lo)a*=2;
    for(;a<=hi;a*=2){
        auto &ts=groups[a];
        for(auto &x:xs)ts.push_back({x,i});
    }
}
Z product(const vector<unsigned> &ps,size_t a,size_t b){
    if(b-a<64){
        Z z=1;
        for(size_t i=a;i<b;i++)z*=ps[i];
        return z;
    }
    size_t c=(a+b)/2;
    return product(ps,a,c)*product(ps,c,b);
}
void batch(L a,vector<Task> &ts) {
    L end=0;
    for(auto &t:ts)end=max(end,rowsData[t.row].hi);
    end=min(end,2*a-1);
    assert(end<4000000000L);
    vector<unsigned> ps;
    for(L lo=a;lo<=end;lo+=1000000){
        L hi=min(end,lo+999999);
        vector<unsigned char> mark(hi-lo+1);
        for(L q:primes){
            if(q*q>hi)break;
            for(L j=max(q*q,(lo+q-1)/q*q);j<=hi;j+=q)mark[j-lo]=1;
        }
        for(L q=lo;q<=hi;q++)if(!mark[q-lo])ps.push_back(q);
    }
    Z G=product(ps,0,ps.size());
    size_t k=1;
    while(k<ts.size())k*=2;
    vector<Z> tree(2*k,1);
    for(size_t i=0;i<ts.size();++i)tree[k+i]=ts[i].x;
    for(size_t i=k-1;i>0;--i)tree[i]=tree[2*i]*tree[2*i+1];
    tree[1]=G%tree[1];
    for(size_t i=2;i<2*k;i++)tree[i]=tree[i/2]%tree[i];
    for(size_t i=0;i<ts.size();i++){
        auto &[x,row]=ts[i];
        auto &[m,s,lo,hi]=rowsData[row];
        ++probes;
        Z d=gcd(tree[k+i],x);
        if(d==1)continue;
        // Every factor of d is a distinct prime in [a, end].
        if(d<Z(a)*a){
            L q=d.get_si();
            if(q>=lo&&q<=hi)test(x,m,s,q);
        }else{
            for(L q:ps){
                if(q>hi)break;
                if(q>=lo&&mpz_divisible_ui_p(d.get_mpz_t(),q))test(x,m,s,q);
            }
        }
    }
}
bool inspect(L p,L r,L t,const Z &m,const Z &s,L lo,L hi){
    ++rows;
    assert(lo>=3000&&lo<=hi&&m*power(lo,6)<=cap);
    set<Z> fs; Z z=m,y=s,w=1;
    for(L q:{3L,5L,p,r,t}){
        L a=0;
        while(z%q==0){z/=q;++a;}
        assert(a>=2&&a%2==0);
        w*=power(q,a/2);
        for(const auto &v:factors[{q,a}])fs.insert(v);
    }
    assert(z==1&&w*w==m);
    vector<pair<Z,Z>> mods;
    for(const auto &v:fs){
        assert(y%v==0&&v>2&&v!=e);
        if(mpz_si_kronecker(-2*e,v.get_mpz_t())<0){++rejected;return true;}
        Z V=1;
        while(y%v==0){y/=v;V*=v;}
        mods.emplace_back(v,V);
    }
    Z P=s/y,Y=sqrt(cap/m);
    if(P<=1||power(2,mods.size())*(Y/P+1)>1000000||Y/P>10000){++residual;return false;}
    ++crt;
    vector<Z> rs(1,0);Z R=1;
    for(const auto &[v,V]:mods){
        Z u=root(v,V)*inv(2*w,V)%V,I=inv(R,V);
        size_t h=rs.size();
        rs.resize(h*2);
        for(size_t j=0;j<h;j++){
            Z b=rs[j];
            for(int sign:{1,-1}){
                Z a=(sign*u-b)*I%V;if(a<0)a+=V;
                rs[j+(sign<0?h:0)]=b+a*R;
            }
        }
        R*=V;
    }
    assert(R==P);classes+=rs.size();
    vector<Z> xs;
    Z L3=power(lo,3);
    for(auto &x:rs){
        assert(x>=0&&x<P);
        for(;x<=Y;x+=P){
            ++lifts;
            if(x<L3||x%2==0||(2*m*x*x+e)%s!=0||gcd(x,sieve)!=1)continue;
            xs.push_back(x);
        }
    }
    trial(m,s,lo,hi,xs);
    return true;
}
void report(){
    cout<<"E "<<e<<" rows "<<rows<<" nonresidue "<<rejected<<" CRT "<<crt
        <<" classes "<<classes<<" lifts "<<lifts<<" active "<<active<<" max "<<big
        <<" trials "<<probes<<" hits "<<hits<<" residual "<<residual<<endl;
}
int main(int argc,char **argv){
    assert(argc==3);
    e=atol(argv[1]);n=atol(argv[2]);assert((e==7||e==11)&&n>0);
    init();
    ifstream in("boxes"+to_string(e));ofstream out("rest"+to_string(e));
    assert(in&&out);
    L p,r,t,lo,hi;Z m,s;
    while(in>>p>>r>>t>>m>>s>>lo>>hi){
        if(!inspect(p,r,t,m,s,lo,hi))out<<p<<" "<<r<<" "<<t<<" "<<m<<" "<<s<<" "<<lo<<" "<<hi<<'\n';
        if(rows%5000==0)report();
    }
    assert(in.eof());out.close();assert(out);
    for(auto &[a,ts]:groups){
        cout<<"slab "<<a<<" tasks "<<ts.size()<<endl;
        batch(a,ts);
    }
    report();
    return 0;
}
