// Integer certificate for the A2 test in the paper.
// Compile as C++17 with assertions enabled. No floating-point arithmetic.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <vector>

using I = long long;
using J = __int128;
constexpr I N=301, N2=N*N, N4=N2*N2, D=6*N2, D2=D*D;
constexpr I M=1000000;                         // Fixed-point scale.
constexpr I lambda=1130*M/1000;                // 1.130
constexpr I c0=6*162*M/(13*N);                 // floor M c (25/2 - 1/26)
constexpr I budget=((36*572-12*44+13*13)*6*M+572*N-1)/(572*N);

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
    I lower=std::max<I>(0,(6*25-26*(a+d))*M/(26*N));
    int i=(u+N)%N;
    lists[i].push_back({v,z,lower});
    lists[(N-i)%N].push_back({v,-z,lower});
}

void make_lists() {
    // Table of forbidden level pairs, verified independently in levels.py.
    const int maxq[]={301,300,299,298,297,136,85,63,50,41,35,31,28,25,23,21,20,18};
    for(int p=0;p<=17;p++)
        for(int q=p;q<=maxq[p];q++) admit(p,N-p-q,q,0);
    for(int d=1;d<=4;d++)
        for(int c=0;c<=N-1-d;c++) admit(1,N-1-d-c,c,d);
}

// A/M is a lower bound on the constant term, q/D the exact slope magnitude.
// Check positivity for all s <= 127/50 by minimizing one quadratic.
bool enough(I A,I q) {
    I B=12*((q*M+D-1)/D)+lambda;
    I C=12*A-budget;
    // 12 M t^2 - B (t+12/5) + C, t=s-12/5 <= 7/50.
    if(25*B<=84*M) return J(48)*M*(5*C-12*B)>5*B*B;
    return 2500*C-6350*B+588*M>0;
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
    I base=(12*M*shifted)/(50*D2)+(lambda*tr)/D;
    if(enough(base+2*(x.lower+y.lower+z.lower)/3,0)) return true;
    I both=base+2*c0+(M*norm)/D2;
    if(enough(both,tr)) return true;
    std::array<State,3> root{x,y,z};
    for(int j=0;j<3;j++){
        State u=root[j],v=root[(j+1)%3],w=root[(j+2)%3];
        I A=3*u.v, B=tr-A, H=3*(v.v-w.v)*(v.v-w.v);
        assert(A>0 && B>0 && A*B>H);
        I one=base+c0+M*(B*B+H)/D2+u.lower;
        if(enough(one,B)) return true;
    }
    ++third_needed;
    for(int j=0;j<3;j++){
        State u=root[j],v=root[(j+1)%3],w=root[(j+2)%3];
        I A=3*u.v, B=tr-A, H=3*(v.v-w.v)*(v.v-w.v);
        // C^2=(u.z+4(v.z+w.z))^2/(648 N^6), divided by A/D or B/D.
        // The difference of cubic components has square (9*u.z+Z)^2/(648 N^6).
        J Z=u.z+4*(v.z+w.z);
        I ca=I(M*Z*Z/(108*N4*A));
        I cb=I(M*Z*Z/(108*N4*B));
        J W=9*u.z+Z;
        I ac=I(M*W*W/(216*N4*A));
        I one=base+c0+M*(B*B+H)/D2+u.lower;
        if(enough(one+ca/2+cb,B)) return true;
        if(enough(both+ac+2*cb,tr)) return true;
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
