#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
using namespace std;
constexpr int d=4,dim=3*d*d+3*d;
using val=int;
constexpr int bits=24;
constexpr val ONE=1<<bits;
constexpr val TARGET=int(81LL*ONE/256)-1;
struct Interval{val lo,hi;};
using Box=array<Interval,dim>;
using Row=array<val,d>;
// Apply the order constraints on the zero probabilities or the unit
// sum constraint on one conditional transition row after a bisection.
inline void normalize(Box &b,int j){
    if(j<3*d){
        for(int i=0;i<d;i++){
            for(int s=0;s<3;s++){
                int k=i+d*s,o=i+d*((s+1)%3),p=i+d*((s+2)%3);
                b[k].lo=max(b[k].lo,ONE-b[o].hi-b[p].hi);
                b[k].hi=min(b[k].hi,ONE-b[o].lo-b[p].lo);
            }
        }
        for(int i=d-2;i>=0;--i)b[i].lo=max(b[i].lo,b[i+1].lo);
        for(int i=1;i<d;++i)b[i].hi=min(b[i].hi,b[i-1].hi);
        for(int i=0;i<d;i++){
            for(int s=1;s<3;s++){
                int k=i+d*s,o=i+d*((s+1)%3),p=i+d*((s+2)%3);
                b[k].lo=max(b[k].lo,ONE-b[o].hi-b[p].hi);
                b[k].hi=min(b[k].hi,ONE-b[o].lo-b[p].lo);
            }
        }
    }else{
        int r=j-j%d;
        int sl=0,sh=0;
        for(int i=r;i<r+d;i++){sl+=b[i].lo;sh+=b[i].hi;}
        for(int i=r;i<r+d;i++){
            int l=max(b[i].lo,ONE-sh+b[i].hi);
            int h=min(b[i].hi,ONE-sl+b[i].lo);
            b[i]={l,h};
        }
    }
}
string word;
struct Record{Row v,pivot;array<Row,d> policy;};
Record history[32];
int start;
// Compute a backward bound and store the choices for the cut heuristic.
// The best conditional row first fills the largest suffix probability.
inline val upper(const Box &b){
    int t=0;
    Row v;v.fill(ONE);
    for(char ch:word){
        int c=ch-48;
        Row order;
        iota(order.begin(),order.end(),0);
        for(int i=1;i<d;++i)
            for(int j=i;j>0&&v[order[j]]>v[order[j-1]];--j)
                swap(order[j],order[j-1]);
        Record &rec=history[t++];
        rec.v=v;
        Row w;
        for(int i=0;i<d;i++){
            int r=3*d+d*d*c+d*i;
            Row &a=rec.policy[i];
            val left=ONE;
            for(int j=0;j<d;j++){a[j]=b[r+j].lo;left-=a[j];}
            int k=0;
            while(k<d && left>0){
                int j=order[k];
                val extra=min(left,b[r+j].hi-a[j]);
                a[j]+=extra;
                left-=extra;
                if(a[j]==b[r+j].hi)++k;
            }
            rec.pivot[i]=v[order[min(k,d-1)]];
            int64_t y=0;
            for(int j=0;j<d;j++)y+=int64_t(a[j])*v[j];
            val x=b[c*d+i].hi;
            w[i]=int((x*((y+ONE-1)>>bits)+ONE-1)>>bits);
        }
        v=w;
    }
    return v[start];
}
uint64_t nodes;
int depth;
// A proof stream records terminal boxes as periods and splits as
// 'A' plus the zero-based coordinate number. The checker independently
// reconstructs the bounds. Floating-point scores only select the cuts.
void emit(char code) { cout.put(code); }
bool solve(const Box &b,int k){
    ++nodes;
    if(k>bits*dim)return false;
    depth=max(depth,k);
    val base=upper(b);
    if(base<=TARGET){emit('.');return true;}
    // Propagate mass along the maximizing choices. Give preference to
    // coordinates whose upper and lower endpoints both matter.
    double positive[dim]={},negative[dim]={},reach[d]={};
    reach[start]=1;
    for(int t=int(word.size())-1;t>=0;--t){
        double next[d]={};
        auto &rec=history[t];
        int c=word[t]-48;
        for(int i=0;i<d;i++){
            if(reach[i]==0)continue;
            int r=3*d+d*d*c+d*i;
            val x=b[c*d+i].hi;
            double z=reach[i]*x/ONE;
            double y=0;
            for(int j=0;j<d;j++){
                double a=rec.policy[i][j]/double(ONE);
                y+=a*rec.v[j];
                next[j]+=z*a;
                int delta=rec.v[j]-rec.pivot[i];
                if(delta>0)positive[r+j]+=z*delta;
                else negative[r+j]-=z*delta;
            }
            positive[c*d+i]+=reach[i]*y;
        }
        copy(next,next+d,reach);
    }
    int j=-1;double best=-1;
    int bonus=1;
    for(int i=0;i<dim;i++){
        auto [lo,hi]=b[i];
        if(hi-lo<2)continue;
        double score=(hi-lo)*(max(positive[i],negative[i])+bonus*min(positive[i],negative[i]));
        if(score>best){j=i;best=score;}
    }
    if(j<0)return false;
    emit(char('A'+j));
    Box p=b,q=b;
    auto [lo,hi]=b[j];
    p[j].hi=q[j].lo=(lo+hi)/2;
    normalize(p,j);normalize(q,j);
    return solve(p,k+1)&&solve(q,k+1);
}
int main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string w;
    while(cin>>w){
        if(w.empty()||w.size()>d*d||w.find_first_not_of("012")!=string::npos)return 1;
        word=string(w.rbegin(),w.rend());
        Box b;b.fill({0,ONE});
        nodes=depth=0;
        for(start=0;start<d;start++)if(!solve(b,0))return 1;
    }
    return cout.good()?0:1;
}
