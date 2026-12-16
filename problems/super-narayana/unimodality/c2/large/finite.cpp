// C2 for 0 <= m < l < 130 and 1 <= k <= l. Adapted from ../finite2.cpp.
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <thread>
#include <vector>

using digit = uint64_t;
template<int limbs> using Word = std::array<digit,limbs>;

template<int limbs>
inline void rec(Word<limbs> &out, const Word<limbs> *x, int a,int b,
                const Word<limbs> *y,int c,int d){
    using Wide = unsigned __int128;
    digit carry=3;
    for(int j=0;j<limbs;++j){
        Wide sum=Wide(x[0][j])+x[-a-b][j]+y[-c][j]+y[-d][j]
                +(~x[-a][j])+(~x[-b][j])+(~y[-c-d][j])+carry;
        out[j]=digit(sum);
        carry=digit(sum>>64);
    }
}

template<int limbs>
bool block(int l,int m){
    const int pad=6*l+6, size=3*l*l+2*pad+2;
    std::vector<Word<limbs>> base(m*m+2*pad+2), first(size), second(size), last(2*pad);
    auto x=base.data()+pad, p=first.data()+pad, b=second.data()+pad;
    auto v=last.data()+pad;
    x[0][0]=1;
    // Build F(0,l)^2 through m^2. In the two arrays compute each squared
    // factor using one recurrence step.
    for(int j=1;j<=m;++j){
        auto in=j%2?x:p, out=j%2?p:x;
        for(int i=0;i<=m*m;++i)
            rec<limbs>(out[i],in+i,m+j,m+j,out+i,j,j);
    }
    if(m%2) std::copy_n(p,m*m+1,x);
    {
        for(int k=1;k<=l;++k){
            int r=k+l, n=m+r, d=m*m+2*k*l;
            auto old=k==1?x:p;
            for(int i=d-2*l+1;i<=d-l;++i) old[i]=old[2*(d-2*l)-i];
            for(int i=0;i<=d-l;++i)
                rec<limbs>(b[i],old+i,r,n,b+i,k,m+k);
            for(int i=d-l+1;i<=d;++i)b[i]=b[2*(d-l)-i];
            for(int i=0;i<=d;++i)
                rec<limbs>(p[i],b+i,r,n,p+i,k,m+k);
            // Two ratios at once. b is only a formal series here.
            for(int i=0;i<=d;++i)
                rec<limbs>(b[i],p+i,k,l,b+i,k+1,l+1);
            // v is the neighbor product, keeping only one block and its prefix.
            std::fill(v-pad,v,Word<limbs>{});
            for(int j=0;j<=d;j+=pad){
                int len=std::min(pad,d-j+1);
                for(int i=0;i<len;++i){
                    rec<limbs>(v[i],b+j+i,m+k,m+l,v+i,m+k+1,m+l+1);
                    int a=limbs-1;
                    while(a>=0 && p[j+i][a]==0 && v[i][a]==0 && v[i-4][a]==0)--a;
                    if(a<0) return false; // The reversed difference must be strictly positive.
                    {
                        int c=a;
                        while(c>=0 && p[j+i][c]==v[i][c])--c;
                        int e=a;
                        while(e>=0 && p[j+i][e]==v[i-4][e])--e;
                        if((j+i < k ? c>=0 : c<0 || p[j+i][c]<v[i][c]) ||
                           e<0 || p[j+i][e]<v[i-4][e]){
                            std::fprintf(stderr,"Unexpected sign or equality m=%d k=%d l=%d j=%d\n",m,k,l,j+i);
                            return false;
                        }
                    }
                }
                std::copy_n(v,pad,v-pad);
            }
        }
    }
    return true;
}

template<int limbs> bool run(int m) {
    if constexpr(limbs>1){
        if(10*m+1 <= 64*(limbs-1))return run<limbs-1>(m);
    }
    for(int j=0;j<m;++j)if(!block<limbs>(m,j))return false;
    return true;
}

int main(int argc,char** argv){
    int start=argc>1?std::atoi(argv[1]):1, end=argc>2?std::atoi(argv[2]):129;
    int jobs=argc>3?std::atoi(argv[3]):2;
    if(start<1||end<start||end>134||jobs<1||jobs>6)return 2;
    std::atomic<int> claim{start};
    std::vector<std::thread> pool;
    while(jobs-->0) pool.emplace_back([&]{
        for(int m=claim++;m<=end;m=claim++){
            if(!run<21>(m))std::exit(1);
            std::printf("l=%d checked %d pairs with strict support\n",m,m*m);
            std::fflush(stdout);
        }
    });
    for(auto& t:pool)t.join();
}
