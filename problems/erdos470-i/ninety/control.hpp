// Fixed trial primes including one near the machine bound. Recompute the
// local eligibility rule by trial division, independently of the sieve.
static bool prime_by_division(L p){
    for(L d=2;d*d<=p;++d)if(p%d==0)return false;
    return p>=2;
}
static bool allowed(L q){
    const Z J=Z(q)*q+q+1;
    if(J%3==0 || J%11==0 || mpz_si_kronecker(-22,J.get_mpz_t())!=1)return false;
    for(L p=3;p<=2000;p+=2)
        if(J%p==0&&prime_by_division(p)){
            Z v=p;
            if(mpz_si_kronecker(-22,v.get_mpz_t())<0)return false;
        }
    return true;
}
static Z positive_mod(const Z &x,const Z &p){
    Z r=x%p;return r<0?Z(r+p):r;
}
static L checks,small,high,excluded;
static void plant(L q,L b,L K,L k,bool clip){
    assert(-K-1<=k&&k<=K);
    const bool can=allowed(q);
    assert(b>=2||can);
    const Z Q=Z(q)*q,J=Q+q+1,B=power(q,b);
    const Z G=(q*B*B-1)/(q-1);
    // One residue from each sign pair. Make z odd with exact valuation b.
    Z P=(Z(1)<<128)-159;
    while(gcd(P,q*G)!=1)P-=2;
    Z x=P/3;
    x+=positive_mod(-k*P-x,B);
    Z z;
    for(;;x+=B){
        z=abs(x+k*P);
        if(z%2!=0&&(z/B)%q!=0&&gcd(z,P*G)==1)break;
    }
    assert(x>0&&2*x<P&&z%B==0&&z/B>Q);
    // Divisor-sum shape is deliberately not required in this arithmetic test.
    // Both signs satisfy the prefix congruence and z satisfies the terminal one.
    const Z s=P;
    Z inverse;
    assert(mpz_invert(inverse.get_mpz_t(),Z(2*z*z).get_mpz_t(),Z(s*G).get_mpz_t()));
    const Z m=positive_mod(-11*inverse,s*G);
    assert((2*m*z*z+11)%(s*G)==0);
    const Z Y=max(Z(K*P),Z(z-clip));
    assert(Y/P==K);
    const Progression row{m,s,P,Y,q,q,{P-x,x}};
    qs.assign(1,unsigned(q));admissible.assign(1,can);
    found.clear();
    Count c=resolve(row);
    assert(c.primes==1&&c.kept==can&&c.charge==2*(K+1));
    assert((find(found.begin(),found.end(),z)!=found.end())==!clip);
    ++checks;
    excluded+=clip;
    high+=(K==2000000000L);
    if(K>10000)return;
    ++small;
    // Direct evaluation at every signed k. Avoid the production modular
    // inversion, progression alignment and quadratic-difference formulas.
    L sq=0,vis=0,zero=0,loc=0;
    vector<Z> expected;
    for(L h=-K-1;h<=K;++h){
        Z a=abs(x+h*P);
        if(a%q!=0)continue;
        Z total=2*m*a*a+11;
        bool square=a%Q==0, sum=can&&total%J==0;
        sq+=square;vis+=can;zero+=sum;
        if(a>Y||a%2==0||total%s!=0)continue;
        loc+=square+sum;
        Z t=a,powerq=1;
        while(t%q==0){t/=q;powerq*=q;}
        Z geom=(q*powerq*powerq-1)/(q-1);
        if(t>Q&&total%(s*geom)==0) {
            assert(square||sum);
            if(square)expected.push_back(a);
            if(sum)expected.push_back(a);
        }
    }
    assert(sq==c.square&&vis==c.lifted&&zero==c.sums&&loc==c.local);
    assert(c.narrow==(vis>0));
    sort(found.begin(),found.end());sort(expected.begin(),expected.end());
    assert(found==expected);
}
int main(){
    e=11;
    for(L q:{3001L,3011L,3137L,1000667L,249999293L}){
        assert(prime_by_division(q));
        assert(allowed(q)==(q!=3001));
        for(L b=1;b<=3;b++){
            if((b==1&&!allowed(q))||(b==3&&q>2000000))continue;
            for(L K:{0L,1L,17L,7000L,2000000000L}){
                if(K==2000000000L&&q<1000000)continue;
                set<L> ks={-K-1,-K,0,K/2,K};
                for(L k:ks)plant(q,b,K,k,false);
                plant(q,b,K,-K-1,true);plant(q,b,K,K,true);
            }
        }
    }
    cout<<"Progression controls "<<checks<<" planted "<<checks-excluded
        <<" clipped "<<excluded<<" direct comparisons "<<small
        <<" maximum K "<<high<<endl;
}
