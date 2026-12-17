// Shared square masks and paired projections. See main.tex for the search.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <vector>
#ifdef NDEBUG
#error This verification requires assertions.
#endif
using namespace std;
using Bits = unsigned __int128;
using Square = array<Bits,9>;
constexpr Bits ONE = 1, ALL = (ONE << 81) - 1;
int size_of(Bits a) {
    return __builtin_popcountll(a) + __builtin_popcountll(a >> 64);
}
int first(Bits a) {
    assert(a != 0);
    return uint64_t(a) ? __builtin_ctzll(a) : 64 + __builtin_ctzll(a >> 64);
}
Bits cell(int r, int c) { return ONE << (9*((r+9)%9) + (c+9)%9); }
Bits closed[81], row[9], col[9], strip[18], inside;
Bits neighborhood(Bits a) {
    Bits out=0;
    for (;a;a&=a-1) out |= closed[first(a)];
    return out;
}
int rotate(int a) { return ((a<<1)&511) | (a>>8); }
bool stable(int a) { return !(a & rotate(a)); }
int best[512]; // independence number on each subset of C9
struct LinePair { Bits points; int slope; };
vector<LinePair> pairs2;
bool type2(int s) { return s==2 || s==7; }
// For an 18-set each row has two entries. Two cyclically adjacent rows
// have disjoint masks whose union is stable. Check the full list this way.
set<Bits> list2;
void extend_rows(Bits a, int i, int head, int prev) {
    if (i==9) {
        if (!(head&prev) && stable(head|prev)) list2.insert(a);
        return;
    }
    for (int b=0;b<512;++b)
        if (size_of(b)==2 && !(b&prev) && stable(b|prev))
            extend_rows(a|(Bits(b)<<(9*i)),i+1,i?head:b,b);
}
void init() {
    for (int i=0;i<9;i++) for (int j=0;j<9;j++) {
        row[i] |= cell(i,j);
        col[j] |= cell(i,j);
        for (int u=-1;u<=1;u++) for (int v=-1;v<=1;v++)
            closed[9*i+j] |= cell(i+u,j+v);
    }
    for (int i=0;i<9;i++) {
        strip[i]=row[i]|row[(i+1)%9];
        strip[i+9]=col[i]|col[(i+1)%9];
    }
    inside=ALL^(strip[0]|strip[9]);
    for (int a=0;a<512;a++)
        for (int b=0;b<512;b++) if (!(b&~a) && stable(b))
            best[a]=max(best[a],size_of(b));
    extend_rows(0,0,0,0);
    assert(list2.size()==36);
    for (int s:{2,4,5,7}) for (int c=0;c<9;c++) {
        Bits a=0;
        for (int i=0;i<9;i++)
            a |= cell(i,s*i+c)|cell(i,s*i+c+(type2(s)?4:2));
        assert(list2.erase(a)==1);
        pairs2.push_back({a,s});
    }
    for (const auto& p:pairs2) for (const auto& q:pairs2)
        if (type2(p.slope)!=type2(q.slope))
            assert(size_of(p.points & q.points)<=6);
}
// T[i] is the yz layer at x=i. Projection across the pair (i,i+1)
// is the union of layers on deleting that coordinate.
Square T;
using Projections=array<Bits,27>;
Projections project(const Square& a) {
    Square Y{},Z{};
    for (int x=0;x<9;x++) for (Bits b=a[x];b;b&=b-1) {
        int q=first(b), y=q/9, z=q%9;
        Y[y] |= cell(x,z);
        Z[z] |= cell(x,y);
    }
    Projections P;
    for (int i=0;i<9;i++) {
        int j=(i+1)%9;
        P[i]=a[i]|a[j]; P[9+i]=Y[i]|Y[j]; P[18+i]=Z[i]|Z[j];
    }
    return P;
}
#include "vote.hpp"
int capacity(Bits a) {
    int twice=0;
    for (int i=0;i<9;i++) {
        int j=(i+1)%9;
        twice+=best[((a>>(9*i))|(a>>(9*j)))&511];
    }
    return twice/2;
}
