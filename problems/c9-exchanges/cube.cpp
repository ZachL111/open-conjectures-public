// Near-maximum codes in one cube. Build with g++ -std=c++17 -O3.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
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
Mask around[81],Y[9],Z[9];
Mask block(Mask a){
    Mask m=0;
    for(;a;a&=a-1)m|=around[first(a)];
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
long long visits[3];
void audit(){
    int n=0;
    for(int x=0;x<9;x++){
        Mask a=layers[x];
        n+=countbits(a);
        assert(!(block(a)&layers[(x+1)%9]));
        for(;a;a&=a-1)assert(countbits(around[first(a)]&layers[x])==1);
    }
    assert(n>=79&&n<=81);
    int best=0;
    for(const Cube &p:planes){
        int hits=0;
        for(int x=0;x<9;x++)hits+=countbits(p[x]&layers[x]);
        best=max(best,hits);
    }
    assert(n-best<=(n==79?2:0));
    ++visits[81-n];
}
// Lists of all allowable point sets inside y=0,1 or z=0,1 in each x layer.
vector<Mask> strip[9];
Mask strips;
void strips_for(int x,int zreq,int yreq,Mask a){
    if(!zreq&&!yreq){strip[x].push_back(a);return;}
    int j=first(zreq?zreq:yreq);
    Mask options=zreq?(Z[j]&(Y[0]|Y[1])):(Y[j]&(Z[0]|Z[1]));
    for(Mask b=options&~block(a);b;b&=b-1){
        int i=first(b),y=i/9,z=i%9;
        int ztake=y<2?(1<<z):0,ytake=z<2?(1<<y):0;
        if((ztake&~zreq)||(ytake&~yreq))continue;
        strips_for(x,zreq-ztake,yreq-ytake,a|(one<<i));
    }
}
bool allowed(int x,Mask a){
    return find(strip[x].begin(),strip[x].end(),a&strips)!=strip[x].end();
}
void search(int x,int cost);
void complete(int x,int cost,Mask a,Mask avail){
    int d=cost+18-countbits(layers[x-1])-countbits(a);
    if(d<=4*x/9 && countbits(a)>=7){
        layers[x]=a;
        if(x==8){
            if(d+18-countbits(layers[8])-countbits(layers[0])<=4)audit();
        }else search(x+1,d);
    }
    if(countbits(a)==11 || d-countbits(avail)>4*x/9)return;
    for(Mask b=avail;b;b&=b-1){
        int j=first(b);
        complete(x,cost,a|(one<<j),b&~around[j]);
    }
}
void search(int x,int cost){
    // cost accounts for the x-1 pairs already completed.
    if(cost==4*x/9){
        // This pair must be full.
        Mask p=layers[x-1];
        for(Mask s:squares)if((p&s)==p && allowed(x,s^p)){
            Mask a=s^p;
            if(x==8 && (block(layers[0])&a))continue;
            layers[x]=a;
            if(x==8){
                if(cost+18-countbits(a)-countbits(layers[0])<=4)audit();
            }else search(x+1,cost);
        }
        return;
    }
    Mask forbid=block(layers[x-1])|(x==8?block(layers[0]):0);
    for(Mask a:strip[x])if(!(a&forbid))
        complete(x,cost,a,all&~(forbid|strips|block(a)));
}
int main(){
    for(int i=0;i<81;i++){
        int y=i/9,z=i%9;
        Y[y]|=one<<i;Z[z]|=one<<i;
        for(int j=-1;j<=1;j++)for(int k=-1;k<=1;k++)around[i]|=bit(y+j,z+k);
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
                        search(2,0);
                    }
                    if(!b)break;
                }
            }
        }
    }
    for(int i=0;i<3;i++)cout<<"size "<<81-i<<" leaves "<<visits[i]<<"\n";
}
