// Compare each production cutoff against rational bounds for its entire arc.
#define main production_main
#include SOURCE
#undef main
#include <cassert>
#include <cstdio>
#ifdef NDEBUG
#error Assertions required
#endif
static_assert(S==1000000000000LL && End==24000 && B==12000);

void real_test(){
    constexpr Z units=1000000000000000000LL, ratio=units/S;
    constexpr int extent=40000;
    vector<Z> lower(extent+1),upper_exp(extent+1);
    lower[0]=upper_exp[0]=units;
    for(int i=1;i<=extent;i++){
        lower[i]=Z(W(lower[i-1])*999000499833374991LL/units);
        upper_exp[i]=Z((W(upper_exp[i-1])*999000499833374992LL+units-1)/units);
    }
    tables();
    assert(Ju(0)==0 && Jl(0)==0 && lo[End]==0 && hi[0]==S && lo[0]==S);
    for(int i=1;i<=End;++i){
        assert(lo[i]*ratio<=lower[i] && upper_exp[i]<=hi[i]*ratio);
        Z a=1644934066848226436LL,b=a+1;
        int n=extent/i;
        for(int h=1;h<=n;h++){
            a-=(upper_exp[h*i]+h*h-1)/(h*h);
            b-=lower[h*i]/(h*h);
        }
        a-=(upper_exp[extent]+n-1)/n;
        assert(Jl(i)*ratio<=a && b<=Ju(i)*ratio);
    }
    assert(Ju(End+1)*ratio>=1644934066848226437LL);
}

void angular_test(int M,int cutoff){
    auto bounds=arcs(M);
    const W grid=B;
    auto cubic=[grid](int x){return W(x)*(6283*grid*grid-10340*W(x)*x);};
    for(int i=0;i<B/2;++i)for(int h=1;h<=H;++h){
        W candidate=bounds[i][h];
        if(candidate>=10*S)continue;
        const int a=h*i,b=h*(i+1);
        // Near zero use M*t >= cutoff/6.284.
        if(b<=B/2 && candidate*h*h*cutoff*(6283*grid*grid-10340*W(b)*b)
           >=W(S)*6284*grid*grid)continue;
        // Else enclose each sine by the nearest endpoint of this arc to
        // an integer, also testing distance 1/2 by concavity of the cubic.
        assert(a/B==b/B);
        const int d=min(a%B,B-b%B);
        assert(d>0);
        W sine=min(cubic(d),cubic(B/2));
        W base=W(S)*1000*grid*grid*grid;
        assert(candidate*h*sine*M>=base ||
               candidate*h*sine*cutoff*grid*1000>=base*6284*(i+1));
    }
    printf("M%d cutoff%d arc cells %d passed\n",M,cutoff,H*B/2);
}

int main(int argc,char** argv){
    real_test();
    for(int i=1;i<argc;i+=2)angular_test(atoi(argv[i]),atoi(argv[i+1]));
}
