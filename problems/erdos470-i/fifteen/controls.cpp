// Plant exact algebraic solutions with m and s independent.
// The real searches never define PLANTED.
#define TESTING
#define PLANTED
#include "far.cpp"
#ifndef MIDDLE
constexpr int frac=64;
#endif
Z power(Z p,int a) {
    Z v;
    mpz_pow_ui(v.get_mpz_t(),p.get_mpz_t(),a);
    return v;
}
int main(){
    L cases=0;
    assert(fegetround()==FE_TONEAREST);
    Stats count;
    for(L q:{3000017L,123456791L,691019713L,qmax/3,qmax*7/8}){
        q|=1;
        for(int a:{2,4,6,8})for(int b:{2,4,6})for(int kind:{0,1,2,3}){
            Z r;
            if(kind==0)r=q+1001;
            if(kind==1)r=q+q/10;
            if(kind==2)r=Z(q)*9;
            if(kind==3)r=Z(q)*q/37;
            r|=1;
            Z Q=power(q,a),C,J,inv;
            for(;;r+=2){
                C=2*Q*power(r,b);
                J=((q*Q-1)/(q-1))*((power(r,b+1)-1)/(r-1));
                if(mpz_invert(inv.get_mpz_t(),J.get_mpz_t(),C.get_mpz_t()))break;
            }
            State t;
            t.h=t.s=C+15*inv;
            t.g=t.m=(t.s*J-15)/C;
            assert(t.m*C+15==t.s*J);
            expected=t.m*(C/2);
            Z d=2*t.m-t.s;assert(d>0);
            Z z=(t.m<<(frac+1))/d;
            if(z+1>=Z(upperA)<<frac)continue;
            W x=scale(z),y=x+1;
            D A=ldexp(z.get_d(),-frac);
            Z z1=z+1;
            D B=nextafter(ldexp(z1.get_d(),-frac),INFINITY);
            for(int i=0;i<8;++i){
                D qs[8];
                for(int j=0;j<8;++j)qs[j]=q+2*(j-i);
                assert(qs[0]>B+2 && qs[7]<2*B);
                recovered=false;
                scan({t,x,y,A,B},qs,qs+8,count);
                assert(recovered);
                ++cases;
            }
        }
    }
    assert(cases>=1500);
    cout<<"planted and recovered "<<cases<<endl;
}
