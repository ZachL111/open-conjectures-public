// Exact positive controls for the floating, scaled integer and exponent tests.
#define PLANTED
#include "third.cpp"
Z power(const Z&p,int a){
    Z x;
    mpz_pow_ui(x.get_mpz_t(),p.get_mpz_t(),a);
    return x;
}
Z geometric(const Z&p,int a){return (power(p,a+1)-1)/(p-1);}
bool acceptable(const Z&j){
    return j%e!=0 && mpz_si_kronecker(-2*e,j.get_mpz_t())==1;
}
int main(){
    assert(fegetround()==FE_TONEAREST);
    bad=1;
#ifdef WHEEL23
    for(unsigned long i=0;i<period;++i){
        unsigned long t=0;
        while(gcd(period+i-t,period)!=1)t+=2;
        assert(t<256);
        gap[i]=t;
    }
#endif
    for(e=7;e<=11;e+=4){
        L count=0;
        for(L seed:{3000017L,123456791L,691019713L,10000000000L,qmax/3,qmax*7/8})
        for(int a:{2,4,6,8})for(int b:{2,4,6})for(int kind:{0,1,2,3}){
            L q=seed|1;
#ifdef WHEEL23
            while(q%3==1||!acceptable(geometric(Z(q),a)))q+=2;
#else
            while(!acceptable(geometric(Z(q),a)))q+=2;
#endif
            Z r;
            if(kind==0)r=q+1001;
            if(kind==1)r=q+q/10;
            if(kind==2)r=Z(q)*9;
            if(kind==3)r=Z(q)*q/37;
            Z Q=power(Z(q),a),C,J,inv;
            for(;;){
                mpz_nextprime(r.get_mpz_t(),r.get_mpz_t());
                if(!acceptable(geometric(r,b)))continue;
                C=2*Q*power(r,b);
                J=geometric(q,a)*geometric(r,b);
                if(mpz_invert(inv.get_mpz_t(),J.get_mpz_t(),C.get_mpz_t()))break;
            }
            State t;
            t.f=1;t.lo=q-20;
            t.h=t.s=C+e*inv;
            t.g=t.m=(t.s*J-e)/C;
            assert(t.m*C+e==t.s*J);
            expected=t.m*(C/2);
            Z d=2*t.m-t.s;
            assert(d>0);
            Z z=(t.m<<(frac+1))/d,z1=z+1;
            W x=scaled(z),y=x+1;
            D A=ldexp(z.get_d(),-frac);
            D B=nextafter(ldexp(z1.get_d(),-frac),INFINITY);
            for(int i=0;i<8;++i){
                D qs[8];
                for(int j=0;j<8;++j)qs[j]=q+2*(j-i);
                assert(qs[0]>B+2 && qs[7]<2*B);
                recovered=false;
                scan({t,q-16,q+16,A,B,x,y},qs,qs+8);
                assert(recovered);
                ++count;
            }
        }
        cout<<"excess "<<e<<" planted and recovered "<<count<<endl;
    }
}
