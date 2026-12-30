// Enumerate the prefix cases and write the hinge and mass profiles. C++17.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>

using namespace std;
using Point = array<int,3>;
using Box = vector<Point>;
using Row = array<int,8>;
using Table = array<Row,256>;
bool agrees(Point x, Point y, int support) {
    for (int j = 0; j < 3; ++j)
        if ((support >> j & 1) && x[j] != y[j]) return false;
    return true;
}

Box all(Point lengths) {
    Box B;
    for (int i=0; i<lengths[0]; ++i)
        for (int j=0; j<lengths[1]; ++j)
            for (int k=0; k<lengths[2]; ++k)
                B.push_back({i,j,k});
    return B;
}

// Assign forbidden lines and point. For each axis, symbols that have appeared
// are 0,...,used[j]-1. A new symbol can always be relabelled to used[j].
struct Prefix {
    Box good;
    array<Point,8> targets{};
};
void visit(Point sizes, int assigned, int level, Point used, Prefix P,
           vector<Prefix>& out) {
    if (level==4) {
        assert(!P.good.empty());
        out.push_back(P);
        return;
    }
    int support = array<int,4>{3,5,6,7}[level];
    if (!(assigned >> level & 1)) {
        visit(sizes, assigned, level+1, used, P, out);
        return;
    }
    Point bounds{};
    for (int j=0;j<3;++j)
        bounds[j] = (support >> j & 1) ? min(sizes[j], used[j]+1) : 1;
    for (Point y : all(bounds)) {
        Point next=used;
        for (int j=0;j<3;++j)
            if (support >> j & 1) next[j]=max(next[j],y[j]+1);
        Prefix Q=P;
        Q.targets[support]=y;
        Q.good.clear();
        for (Point x:P.good)
            if (!agrees(x,y,support)) Q.good.push_back(x);
        visit(sizes, assigned, level+1, next, Q, out);
    }
}

struct TestTable {
    // For each m, record all nonempty support-m cylinders as index sets.
    array<vector<vector<int>>,7> choices;
    vector<int> weight, hits;
    Table H{};
    TestTable(const Box& X, vector<int> w): weight(w), hits(w.size(),0) {
        for (int m=1;m<=6;++m) {
            for (Point y:X) {
                vector<int> col;
                for (int i=0;i<int(X.size());++i)
                    if (agrees(X[i],y,m)) col.push_back(i);
                if (find(choices[m].begin(),choices[m].end(),col)==choices[m].end())
                    choices[m].push_back(col);
            }
        }
        walk(1,0);
    }
    void walk(int m, int mask) {
        if (m==7) { record(mask); return; }
        // m is assigned to the other box.
        walk(m+1,mask);
        // m is assigned to this box.
        for (const auto& col:choices[m]) {
            for (int j:col) ++hits[j];
            walk(m+1,mask+(1<<m));
            for (int j:col) --hits[j];
        }
    }
    void record(int mask) {
        // At fixed singleton and line choices, add the empty-support
        // constant e and choose the best point indicator independently.
        for (int e=0;e<=1;++e) {
            Row count{}, top{};
            for (int j=0;j<int(hits.size());++j) {
                int k=hits[j]+e;
                count[k]+=weight[j];
                top[k]=max(top[k],weight[j]);
            }
            int hinge=0, above=0, spike=0;
            for (int t=7;t>=0;--t) {
                spike=max(spike,top[t]);
                int& plain=H[mask+e][t];
                int& point=H[mask+e+128][t];
                plain=max(plain,hinge);
                point=max(point,hinge+spike);
                above+=count[t];
                hinge+=above;
            }
        }
    }
};

// Weights are constant per box unless the exceptional formula is used.
// A row gives the assignment, the weight choice, the normalizer,
// the eight hinge sums and the eight maximal single-cylinder weights.
void profile(int id, int i, int j, int mode, const Table& U, const Table& V,
             int a, int b, int total) {
    Row h{};
    for (int mask=0;mask<256;++mask)
        for (int t=0;t<8;++t)
            h[t]=max(h[t],a*U[mask][t]+b*V[255-mask][t]);
    cout<<id<<" "<<i<<" "<<j<<" "<<mode<<" "<<total;
    for (int x:h) cout<<" "<<x;
    for (int t=0;t<8;++t)
        cout<<" "<<max(a*U[1<<t][0],b*V[1<<t][0]);
    cout<<"\n";
}

vector<int> weights(const Prefix& B, int split, int mode) {
    vector<int> w;
    for (Point x:B.good) {
        int r=0;
        for (int axis=0;axis<3;++axis) {
            bool matched=false;
            for (int k=0;k<3;++k) {
                int support=array<int,3>{3,5,6}[k];
                if (!(split >> k & 1) && (support >> axis & 1)
                    && x[axis]==B.targets[support][axis]) matched=true;
            }
            if (matched) ++r;
        }
        w.push_back(mode==4?9+2*r:24+6*r);
    }
    return w;
}

int main() {
    ios::sync_with_stdio(false);
    int checked=0;
    for (int b:{2,3}) for (int c:{4,5}) for (int split=0;split<16;++split) {
        Point u{1,b,c}, v{2,5-b,9-c};
        int id=32*(b-2)+16*(c-4)+split;
        vector<Prefix> X,Y;
        visit(u,split,0,{},Prefix{all(u)},X);
        visit(v,15-split,0,{},Prefix{all(v)},Y);
        vector<Table> U;
        for (const auto& A:X)
            U.push_back(TestTable(A.good,vector<int>(A.good.size(),1)).H);
        for (int j=0;j<int(Y.size());++j) {
            int m=int(Y[j].good.size());
            vector<int> w(m,1);
            Table V{};
            for (int mode=0;mode<6;++mode) {
                if (mode>=4) w=weights(Y[j],split,mode);
                if (mode==0 || mode>=4) V=TestTable(Y[j].good,w).H;
                int a=array<int,6>{72,80,100,125,14,35}[mode];
                int step=mode<4?100:1;
                int second=accumulate(w.begin(),w.end(),0)*step;
                for (int i=0;i<int(X.size());++i) {
                    int total=a*int(X[i].good.size())+second;
                    profile(id,i,j,mode,U[i],V,a,step,total);
                    ++checked;
                }
            }
        }
    }
    assert(checked==5700);
}
