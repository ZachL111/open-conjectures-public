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

#include <vector>
#include <array>
#include <omp.h>
using U=unsigned long;
using W=unsigned __int128;
struct Progression {Z m,s,P,Y; L lo,hi; vector<Z> roots;};
vector<Progression> difficult;
struct Count {
    L primes=0, kept=0, narrow=0, square=0, lifted=0, local=0, charge=0, sums=0;
    void add(Count a){
        primes+=a.primes; kept+=a.kept; narrow+=a.narrow; square+=a.square;
        lifted+=a.lifted; local+=a.local; charge+=a.charge; sums+=a.sums;
    }
};
inline U mul(U a,U b,U c){return W(a)*b%c;}
inline U red(const Z &z,U p){return mpz_fdiv_ui(z.get_mpz_t(),p);}
W machine(const Z &z){
    assert(z>=0&&mpz_sizeinbase(z.get_mpz_t(),2)<=128);
    Z v=z>>64;
    return (W(v.get_ui())<<64)+z.get_ui();
}
const L bound=250000000;
vector<unsigned> qs;
vector<unsigned char> admissible;
void build(){
    vector<bool> seen(bound+1);
    Z forbidden=1;
    for(L p:primes) {
        if(p>2000)break;
        Z v=p;
        if(p>=3&&mpz_si_kronecker(-2*e,v.get_mpz_t())<0)forbidden*=p;
    }
    for(L p=3;p<=bound;p+=2)if(!seen[p]){
        for(L v=p*p;v<=bound;v+=2*p)seen[v]=true;
        qs.push_back(p);
        Z J=p*p+p+1;
        bool yes=p%3!=1&&J%e!=0&&mpz_si_kronecker(-2*e,J.get_mpz_t())==1;
        admissible.push_back(yes&&mpz_gcd_ui(nullptr,forbidden.get_mpz_t(),J.get_ui())==1);
    }
}
Count resolve(const Progression &row){
    auto &[m,s,P,Y,lo,hi,rs]=row;
    assert(hi<=bound&&lo>=3000&&P>1);
    Z Y0=Y/P;
    assert(Y0<(Z(1)<<45));
    L K=Y0.get_si();
    Count cnt;
    vector<W> rr;
    for(const Z &x:rs){
        assert(x>0&&x<P);
        if(2*x<P)rr.push_back(machine(x));
    }
    assert(2*rr.size()==rs.size());
    const W period=machine(P);
    Z two=2*m;
    L first=lower_bound(qs.begin(),qs.end(),lo)-qs.begin();
    L last=upper_bound(qs.begin(),qs.end(),hi)-qs.begin();
    cnt.charge=2*L(rr.size())*(K+1);
    for(L i=first;i<last;i++){
        const L q=qs[i],Q=q*q,J=Q+q+1;
        ++cnt.primes;
        if(period%q==0)continue;
        const U neg=Q-inv(P,Q).get_ui();
        const bool can2=admissible[i];
        U pm=0,tm=0,step=0,lin=0,sec=0;
        if(can2){
            ++cnt.kept;
            pm=period%J;tm=red(two,J);
            step=mul(pm,q,J);lin=mul(tm,step,J);
            sec=mul(2*lin,step,J);
        }
        for(W x:rr){
            const L residue=mul(U(x%Q),neg,Q);
            auto check=[&](L k){
                Z z=(Z(U(x>>64))<<64)+U(x)+k*P;
                if(z<0)z=-z;
                assert(z!=0&&z%q==0);
                if(z>Y||z%2==0||(2*m*z*z+e)%s!=0)return;
                ++cnt.local;
                Z a=z; L j=0;
                while(a%q==0){a/=q;++j;}
                if(a<=Q)return;
                Z G=(power(q,2*j+1)-1)/(q-1);
                if((2*m*z*z+e)%(s*G)==0){
                    L w=3;
                    while(w<q&&!mpz_divisible_ui_p(z.get_mpz_t(),w))w+=2;
                    #pragma omp critical(witness)
                    cout<<"divisibility "<<m<<" "<<s<<" "<<q<<" "<<z<<" "<<j<<" obstruction "<<w<<endl;
                }
            };
            // k in [-K-1,K] with q^2 dividing x+kP.
            L offset=K+1;
            for(L k=(residue+offset)%Q-offset;k<=K;k+=Q){
                ++cnt.square;check(k);
            }
            if(!can2)continue;
            L k=(residue+offset)%q-offset;
            if(k>K)continue;
            ++cnt.narrow;
            U start=(U(x%J)+mul(pm,(k%J+J)%J,J))%J;
            U val=(mul(mul(tm,start,J),start,J)+e)%J;
            U dif=mul(lin,2*start+step,J);
            cnt.lifted+=1+(K-k)/q;
            for(;k<=K;k+=q){
                if(val==0){++cnt.sums;check(k);}
                val+=dif;if(val>=U(J))val-=J;
                dif+=sec;if(dif>=U(J))dif-=J;
            }
        }
    }
    return cnt;
}
void progressions(){
    Z room=0;
    for(auto &row:difficult) {
        Z k=row.Y/row.P;
        room+=Z(row.roots.size())*(k+1+(row.hi-row.lo+1)*(1+(2*k+1)/row.lo));
    }
    assert(room<(Z(1)<<63));
    build();
    cout<<"sieve "<<qs.size()<<" large tuples "<<difficult.size()<<endl;
    Count all;

    #pragma omp parallel for schedule(dynamic)
    for(L i=0;i<L(difficult.size());i++){
        auto cnt=resolve(difficult[i]);
        #pragma omp critical
        {
            all.add(cnt);

        }
    }
    cout<<"progression bound "<<all.charge<<" prime trials "<<all.primes<<" eligible "<<all.kept
        <<" square "<<all.square<<" starting values "<<all.narrow<<" visits "<<all.lifted
        <<" zero "<<all.sums<<" exact "<<all.local<<endl;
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
    if(P<=1 || Y/P>2000000000 || mods.size()>20){++residual;return false;}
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
    if((Y/P+1)*rs.size()>200000 && hi<=bound && mpz_sizeinbase(P.get_mpz_t(),2)<=128){
        difficult.push_back({m,s,P,Y,lo,hi,move(rs)});
        return true;
    }
    if((Y/P+1)*rs.size()>1000000){++residual;return false;}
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
    e=atol(argv[1]);n=atol(argv[2]);assert(e==11&&n==90);
    init();
    ifstream in("boxes"+to_string(e));ofstream out("rest"+to_string(e));
    assert(in&&out);
    L p,r,t,lo,hi;Z m,s;
    while(in>>p>>r>>t>>m>>s>>lo>>hi){
        if(!inspect(p,r,t,m,s,lo,hi))out<<p<<" "<<r<<" "<<t<<" "<<m<<" "<<s<<" "<<lo<<" "<<hi<<'\n';
        
    }
    assert(in.eof());out.close();assert(out);
    for(auto &[a,ts]:groups){
        cout<<"slab "<<a<<" tasks "<<ts.size()<<endl;
        batch(a,ts);
    }
    report();progressions();
    return 0;
    return 0;
}
