// Interval verification of the two-point strip inequality.
// g++ -std=c++17 -O3 -ftrapv pair.cpp -o pair && ./pair
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
using I = std::int64_t;
using Box = std::array<I,4>;
using std::max;
using std::min;
constexpr I U = 100000000;
I square(I t) { return t*t; }

// The floating-point estimate is only a starting point.
// The integer comparisons certify the returned floor.
I length(I a, I b) {
    const I n = square(a) + square(b);
    I r = static_cast<I>(std::sqrt(static_cast<double>(n)));
    while (square(r) > n) --r;
    while (square(r+1) <= n) ++r;
    return r;
}
struct Case {
    I K, c, P, q, M, nodes = 0;
    void visit(Box lo, Box hi) {
        ++nodes;
        I x=lo[0], X=hi[0], y=lo[1], Y=hi[1];
        I h=lo[2], H=hi[2], k=lo[3], z=hi[3];
        if (y>X || h>z) return;
        // Lower bound on U^2 times the right side, rounded down.
        I a=max(I(0),K-X), b=max(I(0),K-Y);
        I rhs=P*(a*(K-Y)+(X>K ? K-y : b)*(K-X))/100-1;
        if (M) rhs+=P*(square(a)+square(b))/(100*M);
        I dlo=length(max(I(0),x-Y),max(I(0),k-H));
        I dhi=length(X-y,z-h)+1;
        // Lipschitz bound at depth at least y.
        if (y>0) {
            I grad=U*U/length(y,U/2)+1;
            if ((grad-c)*(grad>c ? dhi : dlo)<=rhs) return;
        }
        // Is zeta X > (X-Y)(1-h) throughout this box?
        bool steep=(k>=H && (k-H)*x>(X-y)*(U-h));
        I high=(U-c)*dhi;
        if (steep)
            high=min(high,U*(length(X,U-h)+1-length(y,U-z))-c*dlo);
        I gain=high+U*(length(Y,z)+1-length(x,h));
        if (!steep) {
            // Only the shallow case needs the second lower bound
            // on the distance difference. Here d <= p sqrt(1+X^-2).
            I du=length(X-y,U)+1;
            if (x>0) du=min(du,(X-y)*(length(x,U)+1)/x+1);
            gain=max(gain,(U-c)*du+U*(length(Y,U)+1-length(x,U)));
        }
        if (gain<=rhs) return;
        int i=0;
        for (int j=1;j<4;++j) if (hi[j]-lo[j]>hi[i]-lo[i]) i=j;
        I mid=(lo[i]+hi[i])/2;
        if (mid==lo[i]) {
            std::cerr<<"unresolved box\n";
            std::exit(EXIT_FAILURE);
        }
        Box left=hi, right=lo;
        left[i]=right[i]=mid;
        visit(lo,left);
        visit(right,hi);
    }
    void run() {
        // Inputs encode 100K, 1000c, 100P, 100q, M.
        std::cout<<K<<" "<<c<<" "<<P<<" "<<q<<" "<<M<<"  ";
        K*=U/100; c*=U/1000; q*=U/100;
        visit({0,0,0,0},{12*U,q,U,U});
        std::cout<<nodes<<" boxes\n";
    }
};
int main() {
    for (Case row : std::array<Case,7>{{
        {158,658,25,152,6}, {164,637,24,157,7}, {171,620,24,165,8},
        {187,607,22,170,0}, {193,588,21,176,0}, {204,570,20,184,0},
        {228,500,17,210,0}
    }}) row.run();
}
