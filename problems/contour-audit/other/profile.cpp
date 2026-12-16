// Compile with -DSOURCE='"../../.../compact.cpp"' -DCAP=16 or 64.
#define TABLES_ONLY
#define main production_main
#include SOURCE
#undef main
#include <cassert>
#include <cstdio>
#ifdef NDEBUG
#error Assertions required
#endif
using I=__int128;
using ReferenceInt=long long;
constexpr ReferenceInt DQ=100000000000000LL;
static_assert(DQ%S==0 && S==10000000000LL && T==100000 && Z==1000 && L==100000);
struct Range{ReferenceInt a,b;};

Range reference(int x,int y,bool circular){
    Range t{DQ,DQ},v=t;
    for(int j=1;j<=40;++j){
        I d=I(y)*y*(2*j)*(2*j+1);
        t={ReferenceInt(I(t.a)*x*x/d),ReferenceInt((I(t.b)*x*x+d-1)/d)};
        if(circular && j%2){v.a-=t.b;v.b-=t.a;}
        else{v.a+=t.a;v.b+=t.b;}
    }
    return {v.a-1,v.b+1};
}

void compare(ReferenceInt k,Range r){
    assert(I(k-eps)*DQ<=I(r.a)*S && I(k+eps)*DQ>=I(r.b)*S);
}
int main(){
    tables();
    for(int i=0;i<=3*T;++i){
        Range r=reference(i,T,true);
        compare(sine[i],r);
        if(i<=157100){
            ReferenceInt k=sine[i]*i/T;
            assert(I(k-eps)*DQ*T<=I(r.a)*i*S);
            assert(I(k+eps)*DQ*T>=I(r.b)*i*S);
        }
    }
    for(int i=0;i<=N;++i){
        Range r=reference(i,2*Z,false);
        compare(hyper[i],r);
        assert(I(flow[i])*r.b*r.b<=I(S)*DQ*DQ);
        assert(I(fhigh[i])*r.a*r.a>=I(S)*DQ*DQ);
    }
    // Half-log increments via atanh of a number below 10^-5.
    constexpr ReferenceInt QL=1000000000000000000LL;
    ReferenceInt a=0,b=0;
    assert(logs[0]==0);
    for(int j=1;j<=CAP*L+1;++j){
        I x=2*j-1,y=I(2)*L*L+I(j)*j+I(j-1)*(j-1);
        assert(x*100000<y);
        I u=I(QL)*x/y;
        ReferenceInt v=ReferenceInt(u+u*u*u/(I(3)*QL*QL));
        a+=v;
        b+=v+4;
        assert(I(logs[j]-eps)*QL<=I(a)*S && I(logs[j]+eps)*QL>=I(b)*S);
    }
    std::printf("profile cap %d sinc %d hyper %d half-log %d passed\n",CAP,3*T+1,N+1,CAP*L+2);
}
