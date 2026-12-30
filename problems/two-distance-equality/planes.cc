// Integer certificate for the A2 test in the equality proof.
// Compile as C++17 with assertions enabled. No floating-point arithmetic.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <vector>

using I = long long;
using J = __int128;
constexpr I N=300, N2=N*N, N4=N2*N2, D=6*N2, D2=D*D;
constexpr I M=1000000;                         // Fixed-point scale.
constexpr I lambda=1122*M/1000;                // 1.122
constexpr I c0=6*162*M/(13*N);                 // floor M c (25/2 - 1/26)
constexpr I budget=701697;  // ceil(M times budget)
constexpr I G=683*M/64;               // M C

struct State {
    I v, z, lower;      // Second moment multiplied by N^2, third by N^3,
                        // and a lower bound on M times the defect at a unit root.
};
std::vector<State> lists[N];

void admit(I a,I b,I c,I d) {
    assert(a+b+c+d==N && std::min({a,b,c,d})>=0);
    I u=-a+c+2*d, v=(a+c+4*d)*N-u*u;
    if (!v) return;    // Constant coordinate precluded by affine rank.
    I z=u*(N2-3*v-u*u)+6*d*N2;
    assert(0<v && 10*v<=3*N2 && std::abs(z)<=N*N2);
    I k=a+d, l=(-a+2*d)*N-u*k;
    I lower=std::max<I>(0,(6*25*M)/(26*N) - (k*(N-k)*M+N2-1)/N2
                          + I(J(l)*l*M/(v*N2)));
    int i=(u+N)%N;
    lists[i].push_back({v,z,lower});
    lists[(N-i)%N].push_back({v,-z,lower});
}

void make_lists() {
    // Table of forbidden level pairs, verified independently in levels.py.
    const int maxq[]={300,299,298,297,296,136,85,63,50,41,35,31,28,25,23,21,20,18};
    for(int p=0;p<=17;p++)
        for(int q=p;q<=maxq[p];q++) admit(p,N-p-q,q,0);
    for(int d=1;d<=4;d++)
        for(int c=0;c<=N-1-d;c++) admit(1,N-1-d-c,c,d);
}

// A/M is a lower bound on the intercept before multiplication by 12.
// q/(256D) is the exact plane slope.
bool enough(I A,I q) {
    I B=12*((q*M+256*D-1)/(256*D))+lambda;
    I C=12*A-budget;
    // G t^2 - B(t+12/5) + C, t=s-12/5 <= 7/50.
    if(25*B<=7*G) return J(4)*G*(5*C-12*B)>5*B*B;
    return 2500*C-6350*B+49*G>0;
}

I total=0, eligible=0, third_needed=0;

bool test(State x,State y,State z) {
    ++total;
    I tr=2*(x.v+y.v+z.v);
    I a=3*x.v, b=tr-a;
    I h2=3*(y.v-z.v)*(y.v-z.v);
    // a, b, tr use denominator D. Squared off-diagonal h2 uses D^2.
    if (a*b<=h2) return true;
    I norm=a*a+b*b+2*h2;
    I shifted=50*norm-10*D*tr+D2;              // denominator 50 D^2
    assert(shifted>=0);
    if (shifted*N>6*50*D2) return true;
    ++eligible;
    I base=(G*shifted)/(50*D2)+(lambda*tr)/D;
    I both=2*c0+(M*norm)/D2;
    I zero=2*(x.lower+y.lower+z.lower)/3;
    if(enough(base+(both+255*zero)/256,tr)) return true;
    if(enough(base+both,256*tr)) return true;
    std::array<State,3> root{x,y,z};
    for(int j=0;j<3;j++){
        State u=root[j],v=root[(j+1)%3],w=root[(j+2)%3];
        I A=3*u.v, B=tr-A, H=3*(v.v-w.v)*(v.v-w.v);
        assert(A>0 && B>0 && A*B>H);
        I one=c0+M*(B*B+H)/D2;
        I minor=c0+M*(A*A+H)/D2 + 255*u.lower;
        if(enough(base+one+minor/256,256*B+A)) return true;
    }
    ++third_needed;
    for(int j=0;j<3;j++){
        State u=root[j],v=root[(j+1)%3],w=root[(j+2)%3];
        I A=3*u.v, B=tr-A, H=3*(v.v-w.v)*(v.v-w.v);
        J Z=u.z+4*(v.z+w.z);
        I cb=I(M*Z*Z/(108*N4*B));
        J W=9*u.z+Z;
        I ac=I(M*W*W/(216*N4*A));
        J U=9*u.z-16*Z;
        I ca=I(M*U*U/(J(216)*N4*A*256));
        I one=c0+M*(B*B+H)/D2;
        I minor=c0+M*(A*A+H)/D2 + 255*u.lower;
        if(enough(base+one+minor/256+ca+(257*cb)/256,256*B+A)) return true;
        if(enough(base+both+ac+2*cb,256*tr)) return true;
        if(enough(base+(both+ac+2*cb+255*zero)/256,tr)) return true;
    }
    return false;
}

int main() {
#ifdef NDEBUG
#error "Keep assertions enabled"
#endif
    make_lists();
    for(int i=0;i<=N/3;i++)
        for(int j=i;j<=(N-i)/2;j++)
            for(auto x:lists[i]) for(auto y:lists[j]) for(auto z:lists[(N-i-j)%N])
                if(!test(x,y,z)){
                    std::cout << "Failed " << i << " " << j << " "
                              << x.v << " " << y.v << " " << z.v << "\n";
                    return 1;
                }
    std::cout << total << " profiles\n" << eligible << " eligible\n"
              << third_needed << " using third moments\nAll verified\n";
}
