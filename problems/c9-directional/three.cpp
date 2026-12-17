#include "masks.hpp"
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
        if (deficit>10) return false;
    }
    return true;
}
int want[9];
using Seq = array<int,9>;
int nextnode[200000][15],node[10],number=1,lowest[200000];
Seq D;
// Choose one cyclic order or reversal of the nine pair deficits
// with a zero first. Store the induced layer sizes as a prefix tree.
void compose(int i,int left){
 if(i<9){
  for(int j=0;j<=left;j++){D[i]=j;compose(i+1,left-j);}
  return;
 }
 if(left||*min_element(D.begin(),D.end())>0)return;
 Seq best{};best.fill(100);
 for(int t=0;t<9;t++)for(int sign:{1,-1})if(!D[t]){
   Seq v{};int sum=0;
   for(int j=0;j<9;j++){sum+=D[(t+j*sign+9)%9];v[j]=sum;}
   Seq u{};int mx=0;
   for(int j=0;j<8;j++)mx=max(mx,v[j]-j-1);
   u[0]=mx;for(int j=1;j<9;j++)u[j]=v[j];
   best=min(best,u);
 }
 best[0]=0;
 Seq a{};int t=0;
 for(int j=0;j<9;j++)t+=(j%2?-1:1)*(best[j]-(j?best[j-1]:0));
 assert(!(t%2));a[0]=9-t/2;
 for(int j=1;j<9;j++)a[j]=18-a[j-1]-best[j-1]+(j>=2?best[j-2]:0);
 assert(a[8]+a[0]+best[8]-best[7]==18);
 int p=1;
 for(int k:a){
  assert(4<=k&&k<=14);
  if(!nextnode[p][k]){assert(number+1<200000);nextnode[p][k]=++number;}
  if(!lowest[p]||lowest[p]>k)lowest[p]=k;
  p=nextnode[p][k];
 }
}
void search(int i,int sum,int used);
void fill_interior(int i,int sum,int used,Bits a,Bits free,int need) {
    if (!need && (node[i+1]=nextnode[node[i]][size_of(a)]) && possible(a,i)) {
        T[i]=a;
        int n=size_of(a);
        if (i==8) {
            if (sum+n>=76) audit();
        } else search(i+1,sum+n,used+18-size_of(T[i-1])-n);
    }
    if (size_of(a)>=14 || (need>0 && capacity(free)<need)) return;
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
    // Bound the next layer using its admissible size and the remaining pairs.
    int need=lowest[node[i]];
    if ((8-i)%2==0) need=max(need,76-sum-9*(8-i));
    Bits free=ALL&~neighborhood(T[i-1]);
    if (i==8) free&=~neighborhood(T[0]);
    fill_strips(i,sum,used,0,free,want[i],max(4,need));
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
        if (n<4 || n>14 || (top(b)|(left_strip(b)<<9))!=want[0]) continue;
        node[2]=nextnode[nextnode[1][n]][18-n];if(!node[2])continue; T[0]=b; T[1]=a^b;
        if ((top(T[1])|(left_strip(T[1])<<9))!=want[1]) continue;
        if (possible(T[0],0) && possible(T[1],1)) search(2,18,0);
    }
}
int main(int argc,char**argv) {
 assert(argc==1 || (argc==3 && atoi(argv[1])>0 && atoi(argv[2])>=0 && atoi(argv[2])<atoi(argv[1])));

    weights();init();for(int n=0;n<=10;n+=2)compose(0,n);
    int triples=0;
    for (const auto& a:pairs2) if (a.slope==2)
    for (const auto& d:pairs2) if (d.slope==2 || d.slope==4)
    for (const auto& e:pairs2) {
        if (top(a.points)!=top(d.points) || left_strip(a.points)!=top(e.points)
            || left_strip(d.points)!=left_strip(e.points)) continue;
        ++triples;
        if(argc==1||(triples-1)%atoi(argv[1])==atoi(argv[2]))seed(a.points,d.points,e.points);
    }
    summary();
}
