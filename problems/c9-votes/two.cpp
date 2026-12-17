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
void search(int i,int sum,int used);
void fill_interior(int i,int sum,int used,Bits a,Bits free,int need) {
    if (!need && possible(a,i)) {
        T[i]=a;
        int n=size_of(a);
        if (i==8) {
            if (sum+n>=76) audit();
        } else search(i+1,sum+n,used+18-size_of(T[i-1])-n);
    }
    if(!need||capacity(free)<need)return;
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
    Bits free=ALL&~neighborhood(T[i-1]);
    if (i==8) free&=~neighborhood(T[0]);
    fill_strips(i,sum,used,0,free,want[i],8+i%2);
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
        if (n!=8 || (top(b)|(left_strip(b)<<9))!=want[0]) continue;
        T[0]=b; T[1]=a^b;
        if ((top(T[1])|(left_strip(T[1])<<9))!=want[1]) continue;
        if (possible(T[0],0) && possible(T[1],1)) search(2,17,1);
    }
}
set<Bits> all17;
void fillrows(Bits a,int i,int head,int prev,int n){
 if(i==9){if(n==17&&!(head&prev)&&stable(head|prev))all17.insert(a);return;}
 for(int b=0;b<512;b++)if(!(b&prev)&&stable(b|prev)){
 int k=size_of(b),t=n+k,rem=8-i;
 if(t+4*(rem/2)+(rem%2?4-max(k,size_of(head)):0)<17)continue;
 fillrows(a|(Bits(b)<<(9*i)),i+1,i?head:b,b,t);}
}
int main(int argc,char** argv){
 assert(argc==1 || (argc==3 && atoi(argv[1])>0 && atoi(argv[2])>=0 && atoi(argv[2])<atoi(argv[1])));
weights();
 init();fillrows(0,0,0,0,0);
 assert(all17.size()==129438);
 int triples=0;
 for(Bits a:all17)
 for(const auto& d:pairs2) if(d.slope==2 || d.slope==4)
 for(const auto& e:pairs2) if(e.slope==2 || e.slope==4){
        if (top(a)!=top(d.points) || left_strip(a)!=top(e.points)
            || left_strip(d.points)!=left_strip(e.points)) continue;
        if(argc==1||triples%atoi(argv[1])==atoi(argv[2]))seed(a,d.points,e.points);
        triples++;
 }
 summary();
}
