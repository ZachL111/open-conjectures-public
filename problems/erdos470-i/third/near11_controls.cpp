// Synthetic pairs for testing both branches in near11.cpp.
#define CHECK_NEAR
#include "near11.cpp"

L next(L x){
    Z a=x;
    mpz_nextprime(a.get_mpz_t(),a.get_mpz_t());
    assert(mpz_fits_slong_p(a.get_mpz_t()));
    return a.get_si();
}
int main(){
    assert(fegetround()==FE_TONEAREST);
    setup();
    L tests=0;
    for(L start:{400000000L,20000000000L,100000000000L,500000000000L,1500000000000L,2250000000000L}){
        L q=targetQ=next(start);
        L w=L(sqrt(D(q)));
        for(L seed:{q+100,3*q/2,3*q,100*q,q*w/5,q*w}){
            for(int a:{2,4,6})for(int b:{2,4,6}){
                L r=seed;
                Z J,C,i;
                do {
                    r=next(r);
                    J=geo(q,a)*geo(r,b);
                    C=2*powi(q,a)*powi(r,b);
                }while(!mpz_invert(i.get_mpz_t(),J.get_mpz_t(),C.get_mpz_t()));
                targetR=r;
                State t;
                t.h=t.s=C+((11*i)%C);
                t.g=t.m=(t.s*J-11)/C;
                assert(t.s*J==t.m*C+11);
                Z n=2*t.g,d=n-t.h;
                assert(d>0 && n/d>100000000 && n/d<3000000000000L);
                L K=Z(n/d).get_si();
                L p=fromPole,z=fromBand;
                job(t,n,d,K);
                if(q<K+3*L(sqrt(D(K)))+5)assert(fromPole>p);
                else assert(fromBand>z);
                ++tests;
            }
        }
    }
    cout<<"planted "<<tests<<" pole "<<fromPole<<" band "<<fromBand<<endl;
}
