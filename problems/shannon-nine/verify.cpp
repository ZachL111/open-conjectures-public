// Exhaustive verification of the labelled-slice lemma for the nine-cycle.
// g++ -std=c++17 -O3 -march=native verify.cpp -o verify && ./verify
#include <algorithm>
#include <array>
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
constexpr int DEN = 2520; // lcm(1,...,9)
constexpr uint64_t SCALE = uint64_t(DEN)*DEN*DEN;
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
vector<Square> models;
bool type2(int s) { return s==2 || s==7; }
int slope(Bits a) {
    for (const auto& p:pairs2) if (a==p.points) return p.slope;
    assert(false);
    return 0;
}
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
    for (int u:{2,4,5,7}) for (int v:{2,4,5,7})
        if (type2(u)!=type2(v)) for (int c=0;c<9;c++) {
            Square model{};
            for (int i=0;i<9;i++) for (int j=0;j<9;j++)
                model[i] |= cell(j,u*i+v*j+c);
            models.push_back(model);
        }
    assert(models.size()==72);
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
Bits totals[5], maximal[5];
uint64_t leaves[5], exceptional[5];
int prefixes(const Projections& p) {
    int n=0;
    for (int j=0;j<9;j++) {
        int d=0; bool ok=true;
        for (int i=0;i<9;i++) {
            d += 18-size_of(p[(j+i)%9]);
            if (d>i) ok=false;
        }
        n+=ok;
    }
    return n;
}
void audit() {
    int n=0;
    bool maximal_set=true;
    for (int j=0;j<9;j++) {
        n+=size_of(T[j]);
        Bits others=T[(j+8)%9]|T[(j+1)%9];
        assert(!(T[j]&neighborhood(others)));
        for (Bits b=T[j];b;b&=b-1)
            assert(size_of(closed[first(b)]&T[j])==1);
        if (neighborhood(T[j]|others)!=ALL) maximal_set=false;
    }
    assert(77<=n && n<=81);
    auto p=project(T);
    // Find any suitable model. Its uniqueness is unnecessary.
    int exceptions=-1;
    for (const auto& m:models) {
        if ((m[0]|m[1])!=p[0]) continue;
        int ov=0;
        for (int j=0;j<9;j++) ov+=size_of(T[j]&m[j]);
        if (ov<65) continue;
        auto q=project(m);
        int k=0;
        for (int j=0;j<27;j++) {
            int h=2*size_of(p[j]&q[j])-size_of(p[j]);
            if (h<4) { k=100;break; }
            if (h>8) continue; // sum of margins for opposite types <= 12
            int s=slope(q[j]);
            for (const auto& a:pairs2)
                if (type2(s)!=type2(a.slope) &&
                    2*size_of(p[j]&a.points)-size_of(p[j])>=4) {
                    k++;break;
                }
        }
        if (k<=(n==77)) { exceptions=k; break; }
    }
    assert(exceptions>=0);
    int d=81-n;
    ++leaves[d]; exceptional[d]+=exceptions;
    int fy=0,fz=0;
    for (int j=0;j<9;j++) {
        fy += size_of(p[9+j])==18;
        fz += size_of(p[18+j])==18;
    }
    int rx=prefixes(p);
    assert(rx>0 && fy>0 && fz>0);
    uint64_t weight=8*729*SCALE/(rx*fy*fz);
    totals[d]+=weight;
    if (maximal_set) maximal[d]+=weight;
}
// Upper bound on additional independent points in the yz mask a.
int capacity(Bits a) {
    int twice=0;
    for (int i=0;i<9;i++) {
        int j=(i+1)%9;
        twice+=best[((a>>(9*i))|(a>>(9*j)))&511];
    }
    return twice/2;
}
// For each transverse paired plane the occupied counts k_0,...,k_i
// have adjacent sums <=4. Bound the missing suffix by pairing its rows.
int partial[9][18], initial[18];
bool possible(Bits a,int i) {
    for (int base:{0,9}) {
        int deficit=0;
        for (int j=base;j<base+9;j++) {
            int k=size_of(a&strip[j]);
            if (!i) initial[j]=k;
            partial[i][j]=(i?partial[i-1][j]:0)+k;
            int rem=8-i, upper=partial[i][j]+4*(rem/2);
            if (rem%2) upper+=4-max(k,initial[j]);
            deficit+=max(18-upper,abs(2-k));
        }
        if (deficit>8) return false;
    }
    return true;
}
int want[9];
void search(int i,int sum,int used);
void fill_interior(int i,int sum,int used,Bits a,Bits free,int need) {
    if (!need && possible(a,i)) {
        T[i]=a;
        int n=size_of(a);
        if (i==8) {
            if (sum+n>=77) audit();
        } else search(i+1,sum+n,used+18-size_of(T[i-1])-n);
    }
    if (need>0 && capacity(free)<need) return;
    for (Bits b=free;b;b&=b-1) {
        int q=first(b);
        fill_interior(i,sum,used,a|(ONE<<q),b&~closed[q],max(0,need-1));
    }
}
// The two prescribed paired strips each have a projected mask. For
// every required position choose its lift in one of the two layers.
void fill_strips(int i,int sum,int used,Bits a,Bits free,int demand,int need) {
    if (!demand) {
        fill_interior(i,sum,used,a,free&inside,max(0,need-size_of(a)));
        return;
    }
    int j=first(demand);
    Bits mask=j<9?(col[j]&strip[0]):(row[j-9]&strip[9]);
    for (Bits b=mask&free;b;b&=b-1) {
        int q=first(b), next=demand^(1<<j);
        if (q/9<2 && q%9<2) {
            int other=j<9 ? 9+q/9 : q%9;
            if (!(next&(1<<other))) continue;
            next^=1<<other;
        }
        fill_strips(i,sum,used,a|(ONE<<q),free&~closed[q],next,need);
    }
}
void search(int i,int sum,int used) {
    // Prefix of i consecutive pairs has total deficit at most i-1.
    int need=18-size_of(T[i-1])-(i-1-used);
    if ((8-i)%2==0) need=max(need,77-sum-9*(8-i));
    Bits free=ALL&~neighborhood(T[i-1]);
    if (i==8) free&=~neighborhood(T[0]);
    fill_strips(i,sum,used,0,free,want[i],max(5,need));
}
int top(Bits a) { return (a|(a>>9))&511; }
int left_strip(Bits a) {
    int b=0;
    for (int j=0;j<9;j++) if (a&row[j]&strip[9]) b|=1<<j;
    return b;
}
void seed(Bits a,Bits d,Bits e) {
    for (int i=0;i<9;i++)
        want[i]=((d>>(9*i))&511) | (((e>>(9*i))&511)<<9);
    for (Bits b=a;b;b=(b-1)&a) {
        int n=size_of(b);
        if (n<5 || n>13 || (top(b)|(left_strip(b)<<9))!=want[0]) continue;
        T[0]=b; T[1]=a^b;
        if ((top(T[1])|(left_strip(T[1])<<9))!=want[1]) continue;
        if (possible(T[0],0) && possible(T[1],1)) search(2,18,0);
    }
}
int main() {
    init();
    int triples=0;
    for (const auto& a:pairs2) if (a.slope==2)
    for (const auto& d:pairs2) if (d.slope==2 || d.slope==4)
    for (const auto& e:pairs2) {
        if (top(a.points)!=top(d.points) || left_strip(a.points)!=top(e.points)
            || left_strip(d.points)!=left_strip(e.points)) continue;
        ++triples;
        seed(a.points,d.points,e.points);
    }
    cout<<"plane triples "<<triples<<"\n";
    cout<<"size normalized exceptional labelled maximal\n";
    for (int d=0;d<=4;d++) {
        assert(totals[d]%SCALE==0 && maximal[d]%SCALE==0);
        cout<<81-d<<" "<<leaves[d]<<" "<<exceptional[d]<<" "
            <<uint64_t(totals[d]/SCALE)<<" "<<uint64_t(maximal[d]/SCALE)<<"\n";
    }
}
