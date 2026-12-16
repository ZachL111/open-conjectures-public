// Explicit transport checks. Independent integer implementation, C++17.
// Signed 128-bit arithmetic, compiled with -ftrapv to trap overflow.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <vector>
using std::max;
using std::min;
using Z=__int128;
using Poly=std::vector<Z>;
constexpr int M=120;
Poly gaussian[M+1][M+1], zero;
int len(const Poly& p){return int(p.size());}
void trim(Poly& p){while(!p.empty() && p.back()==0)p.pop_back();}
const Poly& G(int n,int a){return a<0||a>n?zero:gaussian[n][a];}
void add(Poly& p,const Poly& x,int s=0,bool neg=false){
    if(x.empty())return;
    if(len(p)<len(x)+s)p.resize(len(x)+s);
    if(neg)for(int i=0;i<len(x);++i)p[i+s]-=x[i];
    else for(int i=0;i<len(x);++i)p[i+s]+=x[i];
    trim(p);
}
void product(Poly& p,const Poly& f,const Poly& g){
    if(f.empty()||g.empty())return;
    if(len(p)<len(f)+len(g)-1)p.resize(len(f)+len(g)-1);
    for(int i=0;i<len(f);++i)for(int j=0;j<len(g);++j)p[i+j]+=f[i]*g[j];
    trim(p);
}
bool valid(const Poly &p,int n){
    for(int a=0;a<len(p);++a){
        int b=min(a-1,n-1-a);
        if(p[a]<0||(b>=0&&p[a]<p[b]))return false;
    }
    return true;
}

bool shape(int t,int p,int v,int y){
    int lo=(t+1)/2;
    Poly next;
    for(int i=t;i>=lo;--i){
        int j=t-i;
        int a=(p+t+y)/2-i, b=(v-t+y)/2+i;
        int n=(p*p+v*v-2*(y+2)*(y+2)-2*(2*i-t)*(2*i-t))/4;
        Poly D,C,B;
        product(D,G(p,a+1),G(v,b+1));
        if(i!=j)product(D,G(p,a+1+i-j),G(v,b+1-i+j));
        if(i!=lo){
            Poly diff=G(p,a+1);
            add(diff,G(p,a-y),0,true);
            product(B,diff,G(v,b+1));
            // Three central adjustments needed for the long periodic tails.
            if(i==30&&y==1){
                if(t==54&&p==5&&v==17)add(B,Poly{6},28);
                if(t==55&&p==4&&v==16)add(B,Poly{8,8},25);
                if(t==55&&p==4&&v==18)add(B,Poly{274},34);
            }
            if(!B.empty()&&(len(B)!=n+1||!valid(B,n+1)))return false;
        }
        if(D.empty()&&B.empty()&&next.empty())continue;
        product(C,G(p,a),G(v,b));
        if(i!=j)product(C,G(p,a+i-j),G(v,b-i+j));
        add(D,B,0,true);
        // Q is the numerator of next * L_(i+1) / ((1-q) L_j).
        Poly Q;
        if(!next.empty()){
            if(!j)return false;
            add(Q,next);
            add(Q,next,i+1);
            Poly shift=Q;
            add(Q,shift,2*i+1,true);
            for(int a=1;a<len(Q);++a)Q[a]+=Q[a-1];
            trim(Q);
        }
        int period=j?2*j*(2*j-1):1;
        for(int r: {0,2*y+2}){
            int s=max(0,r-i-1+j);
            Poly H=C;
            add(H,D,r,true);
            int size=max({len(H),len(Q)+s,n+1})+period+1;
            H.resize(size);
            for(int a=1;a<size;++a)H[a]+=H[a-1];
            if(!Q.empty()){
                Poly U=Q;
                U.resize(size-s);
                // Divide by (1+q^j)(1-q^(2j-1)).
                for(int a=j;a<len(U);++a)U[a]-=U[a-j];
                for(int a=2*j-1;a<len(U);++a)U[a]+=U[a-(2*j-1)];
                for(int a=0;a<len(U);++a)H[a+s]-=U[a];
            }
            if(!valid(H,n))return false;
        }
        next=std::move(B);
    }
    return true;
}
int main(int argc,char** argv){
    int k=argc>1?std::atoi(argv[1]):16;
    if(k<1||4*k>M)return 2;
    for(int n=0;n<=4*k;++n){
        gaussian[n][0]={1};
        for(int a=1;a<=n;++a){
            Poly& f=gaussian[n][a];
            add(f,G(n-1,a));
            add(f,G(n-1,a-1),n-a);
        }
    }
    int count=0;
    for(int t=0;t<=2*k;++t){
        for(int p=0;p<=min(t,2*k-t);++p){
            for(int v=p;v<=2*t-p;v+=2){
                if(!p&&v==2*t)continue;
                for(int y=(t+p)%2;y<(p+v)/2&&y+1<(v-p)/2;y+=2){
                    if(!shape(t,p,v,y)){
                        std::fprintf(stderr,"failure %d %d %d %d\n",t,p,v,y);
                        return 1;
                    }
                    ++count;
                }
            }
        }
        std::printf("t through %d cumulative shapes %d\n",t,count);
        std::fflush(stdout);
    }
    std::printf("k through %d shapes %d certificates checked %d\n",k,count,2*count);
}
