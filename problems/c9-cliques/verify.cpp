// Based on the strip search in c9-exchanges/cube.cpp. GNU C++17, -O3.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <map>
#include <vector>
#ifdef NDEBUG
#error Assertions are part of the proof.
#endif
using namespace std;
using Mask = unsigned __int128;
using Cube = array<Mask,9>;
constexpr Mask one=1, all=(one<<81)-1;
int countbits(Mask a){return __builtin_popcountll(a)+__builtin_popcountll(a>>64);}
int first(Mask a){assert(a);return uint64_t(a)? __builtin_ctzll(a):64+__builtin_ctzll(a>>64);}
Mask bit(int y,int z){return one<<(9*((9+y)%9)+(9+z)%9);}
Mask Y[9],Z[9],unit[81];
Mask block(Mask a){
    Mask m=0;
    for(;a;a&=a-1)m|=unit[first(a)];
    return m;
}
bool stable(int a){return !(a&(((a<<1)&511)|(a>>8)));}
set<Mask> squares;
void grow(Mask a,int y,int head,int prev){
    if(y==9){if(!(prev&head)&&stable(prev|head))squares.insert(a);return;}
    for(int b=0;b<512;b++)
        if(countbits(b)==2 && !(prev&b) && stable(prev|b))
            grow(a|(Mask(b)<<(9*y)),y+1,y?head:b,b);
}
Mask square(int s,int c){
    Mask a=0;
    for(int y=0;y<9;y++)a|=bit(y,s*y+c)|bit(y,s*y+c+(s==2||s==7?4:2));
    return a;
}
vector<Cube> planes;
Cube layers;
long long visits[6][6];
map<Cube,Cube> alphabets;
void inspect(const Cube &c,int r){
    vector<Cube> sub;
    for(const Cube &p:planes){
        bool contained=true;
        for(int i=0;i<9;i++)if(p[i]&~c[i])contained=false;
        if(contained)sub.push_back(p);
    }
    if(r==5){
        if(sub.size()==1)alphabets.emplace(c,layers);
        return;
    }
    if(r!=4)return;
    for(int x=0;x<9;x++)for(Mask a=c[x];a;a&=a-1){
        Mask t=one<<first(a);
        int keep=0;
        for(const Cube &p:sub)if(!(p[x]&t))keep++;
        if(keep==1){
            Cube b=c; b[x]^=t;
            alphabets.emplace(b,layers);
        }
    }
}
void classify(){
    long long total=0;int orbits=0;
    while(!alphabets.empty()){
        Cube c=alphabets.begin()->first, origins=alphabets.begin()->second;
        set<Cube> orbit;
        vector<array<int,3>> holes;
        for(int i=0;i<9;i++)for(Mask a=all^c[i];a;a&=a-1)
            holes.push_back({i,first(a)/9,first(a)%9});
        assert(holes.size()==86);
        array<int,3> p={0,1,2};
        do {
            for(int i=0;i<729;i++)for(int s=0;s<8;s++){
                Cube b;b.fill(all);
                array<int,3> u;
                for(auto &v:holes){
                    u=v;
                    for(int j=0,t=i;j<3;j++,t/=9)
                        u[j]=(9+t%9+((s>>j)&1?-1:1)*v[p[j]])%9;
                    b[u[0]]^=bit(u[1],u[2]);
                }
                orbit.insert(b);
            }
        }while(next_permutation(p.begin(),p.end()));
        total+=orbit.size();orbits++;
        for(auto &b:orbit)alphabets.erase(b);
        cout<<"orbit "<<orbits<<" size "<<orbit.size()<<" holes";
        for(int i=0;i<9;i++)for(Mask a=all^c[i];a;a&=a-1)
            cout<<" "<<i<<first(a)/9<<first(a)%9;
        cout<<" origins";
        for(int i=0;i<9;i++)for(Mask a=origins[i];a;a&=a-1)
            cout<<" "<<i<<first(a)/9<<first(a)%9;
        cout<<"\n";
    }
    cout<<"orbits "<<orbits<<" alphabets "<<total<<"\n";
}
void audit(){
    int n=0,r=648;
    Cube cover{};
    for(int i=0;i<9;i++){
        n+=countbits(layers[i]);
        cover[i]=block(layers[i]|layers[(i+8)%9]);
        r-=countbits(cover[i]);
    }
    assert(n==81 && 0<=r && r<=5);
    int best=0;
    for(const Cube &p:planes){
        int hits=0;
        for(int x=0;x<9;x++)hits+=countbits(p[x]&layers[x]);
        best=max(best,hits);
    }
    int t=81-best;
    assert((r==0 && t==0) || (r==3 && t==1) ||
           (r==4 && t==2) || (r==5 && t>=1 && t<=3));
    ++visits[r][t];
    inspect(cover,r);
}
// Lists of all allowable point sets inside y=0,1 or z=0,1 in each x layer.
vector<Mask> strip[9];
Mask strips;
void strips_for(int x,int zreq,int yreq,Mask a){
    if(!zreq&&!yreq){strip[x].push_back(a);return;}
    int j=first(zreq?zreq:yreq);
    Mask options=zreq?(Z[j]&(Y[0]|Y[1])):(Y[j]&(Z[0]|Z[1]));
    for(Mask b=options&~a;b;b&=b-1){
        int i=first(b),y=i/9,z=i%9;
        int ztake=y<2?(1<<z):0,ytake=z<2?(1<<y):0;
        if((ztake&~zreq)||(ytake&~yreq))continue;
        strips_for(x,zreq-ztake,yreq-ytake,a|(one<<i));
    }
}
bool allowed(int x,Mask a){
    return find(strip[x].begin(),strip[x].end(),a&strips)!=strip[x].end();
}
int row(Mask a,int y){return (a>>(9*y))&511;}
int price(int m,int n){return 3*n+4-2*countbits(m|((m<<1)&511)|(m>>8));}
struct Step{int b,fee;};
vector<Step> nexts[512][4];
void search(int x,int cost,int n);
void finish(int x,int cost,int n,Mask a){
    layers[x]=a;
    int d=cost+18+3*(countbits(a)+countbits(layers[x-1]))-countbits(block(a|layers[x-1]));
    if(d>5*x/9)return;
    n+=countbits(a);
    // Unfinished pairs have sum of signed deviations bounded by 5-d.
    int rem=2*(81-n)+countbits(layers[0])+countbits(a);
    if(abs(rem-18*(9-x))>5-d)return;
    if(x==8){
        if(n==81 && d+18+3*(countbits(a)+countbits(layers[0]))-countbits(block(a|layers[0]))<=5)audit();
    }else search(x+1,d,n);
}
void complete(int x,int cost,int n,Mask a,int y,int budget,int back){
    Mask p=layers[x-1];
    int i=(y+8)%9;
    int q=row(p,i),r=row(p,y%9),s=row(a,i);
    int m=q|r|s;
    int tot=countbits(q)+countbits(r)+countbits(s);
    if(y==9){
        int b=row(a,0);
        if(price(m|b,tot+countbits(b))<=budget)finish(x,cost,n,a);
        return;
    }
    int extra=3*(tot-countbits(m));
    for(Step v:nexts[m][row(a,y)]){
        int pay=extra+v.fee;
        if(pay>budget)break;
        int t=back;
        if(x==8){
            int h=row(layers[0],i),j=row(layers[0],y);
            t-=price(h|j|s|v.b,countbits(h)+countbits(j)+countbits(s)+countbits(v.b));
            if(t<0)continue;
        }
        complete(x,cost,n,a|(Mask(v.b)<<(9*y)),y+1,budget-pay,t);
    }
}
void search(int x,int cost,int n){
    if(cost==5*x/9){
        Mask p=layers[x-1];
        for(Mask s:squares)if((p&s)==p && allowed(x,s^p))finish(x,cost,n,s^p);
    }else for(Mask a:strip[x]){
        int q=row(layers[x-1],0),r=row(layers[x-1],1),s=row(a,0),b=row(a,1);
        int fee=price(q|r|s|b,countbits(q)+countbits(r)+countbits(s)+countbits(b));
        if(fee<=2*(5*x/9-cost))complete(x,cost,n,a,2,2*(5*x/9-cost)-fee,2*(5-cost));
    }
}
int main(){
    for(int m=0;m<512;m++)for(int fee=0;fee<=8;fee++)for(int b=0;b<512;b++){
        int v=price(m|b,countbits(m)+countbits(b));
        assert(v>=0);
        if(v==fee)nexts[m][b&3].push_back({b,v});
    }
    for(int i=0;i<81;i++){
        int y=i/9,z=i%9;
        Y[y]|=one<<i;Z[z]|=one<<i;
        for(int j=0;j<=1;j++)for(int k=0;k<=1;k++)unit[i]|=bit(y+j,z+k);
    }
    strips=Y[0]|Y[1]|Z[0]|Z[1];
    grow(0,0,0,0);
    assert(squares.size()==36);
    for(int s:{2,4,5,7})for(int c=0;c<9;c++)assert(squares.count(square(s,c)));
    for(int u:{2,4,5,7})for(int v:{2,4,5,7})if((u==2||u==7)!=(v==2||v==7))
    for(int c=0;c<9;c++){
        Cube p{};
        for(int x=0;x<9;x++)for(int y=0;y<9;y++)p[x]|=bit(y,u*x+v*y+c);
        planes.push_back(p);
    }
    for(Mask d:squares)for(Mask e:squares){
        bool viable=true;
        for(int x=0;x<9;x++){
            strip[x].clear();
            strips_for(x,(d>>(9*x))&511,(e>>(9*x))&511,0);
            if(strip[x].empty()){viable=false;break;}
        }
        if(!viable)continue;
        for(int c=0;c<9;c++){
            Mask s=square(2,c);
            for(Mask a:strip[0]){
                if((a&s)!=a||!allowed(1,s^a))continue;
                Mask free=s&~strips;
                for(Mask b=free;;b=(b-1)&free){
                    int k=countbits(a|b);
                    if(k>=7 && k<=11){
                        layers[0]=a|b;layers[1]=s^layers[0];
                        search(2,0,18);
                    }
                    if(!b)break;
                }
            }
        }
    }
    for(int r=0;r<=5;r++)for(int t=0;t<=5;t++)if(visits[r][t])cout<<"loss "<<r<<" distance "<<t<<" leaves "<<visits[r][t]<<"\n";
    classify();
}
