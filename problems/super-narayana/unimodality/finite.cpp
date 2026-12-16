// Exact finite core of C1. Requires C++17 and a compiler with __int128.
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
// All arithmetic takes place modulo 2^(64*limbs).  Carry encoding for
// 4 positive and 3 negative digits uses unsigned __int128 and a bias of 3.
template<int limbs>
inline void recurrence(Word<limbs> &out,
        const Word<limbs>& a, const Word<limbs>& b, const Word<limbs>& c,
        const Word<limbs>& d, const Word<limbs>& e, const Word<limbs>& f,
        const Word<limbs>& g) {
    using Wide = unsigned __int128;
    digit carry=3;
    for(int j=0;j<limbs;++j){
        Wide sum = Wide(a[j])+b[j]+c[j]+d[j]+(~e[j])+(~f[j])+(~g[j])+carry;
        out[j]=digit(sum);
        carry=digit(sum>>64);
    }
}

template<int limbs>
bool core(int m){
    // D_0=(1-q)*G(2m,m). Build it using (1-q^(m+j))/(1-q^j).
    bool saw_exception = false;
    const int pad=6*m+4, size=3*m*m/2+pad*2+8;
    std::vector<Word<limbs>> base(size), first(size), second(size);
    auto x=base.data()+pad;
    x[0][0]=1;
    x[1].fill(UINT64_MAX);
    const Word<limbs> zero{};
    for(int j=1;j<=m;++j){
        for(int i=m*m+1;i>=m+j;--i)
            recurrence<limbs>(x[i], x[i],zero,zero,zero,x[i-m-j],zero,zero);
        for(int i=j;i<=m*m+1;++i)
            recurrence<limbs>(x[i], x[i],x[i-j],zero,zero,zero,zero,zero);
    }
    // For fixed l, move from k-1 to k. Restore only the needed upper tail
    // using D_i = -D_(degree-i).
    for(int l=1;l<m;++l){
        auto prev=x, next=first.data()+pad;
        for(int k=1;k<=l;++k){
            int old=m*m+2*(k-1)*l+1, top=(old+2*l)/2;
            for(int i=old/2+1;i<=top;++i)
                recurrence<limbs>(prev[i],zero,zero,zero,zero,prev[old-i],zero,zero);
            int r=k+l, n=m+r;
            digit high=0;
            for(int i=0;i<=top;++i){
                recurrence<limbs>(next[i],prev[i],prev[i-r-n],next[i-k],next[i-k-m],
                                   prev[i-r],prev[i-n],next[i-2*k-m]);
                high |= next[i][limbs-1];
                if (2*i < old+2*l && next[i][0] == 0 && next[i] == zero) {
                    if (m == 3 && k == 1 && l == 1 && i == 5) {
                        saw_exception = true;
                    } else {
                        std::fprintf(stderr,"Extra tie m=%d k=%d l=%d at %d\n",m,k,l,i);
                        return false;
                    }
                }
            }
            if(high>>63){
                std::fprintf(stderr,"Negative at m=%d k=%d l=%d\n",m,k,l);
                return false;
            }
            prev=next;
            next=(k%2?second:first).data()+pad;
        }
    }
    return saw_exception == (m == 3);
}

template<int limbs> bool run(int m) {
    if constexpr(limbs>1){
        if(5*m+2 <= 64*(limbs-1))return run<limbs-1>(m);
    }
    return core<limbs>(m);
}

int main(int argc,char** argv){
    int start=argc>1?std::atoi(argv[1]):1, end=argc>2?std::atoi(argv[2]):199;
    int jobs=argc>3?std::atoi(argv[3]):2;
    if(start<1||end<start||end>204||jobs<1||jobs>6)return 2;
    std::atomic<int> claim{start};
    std::vector<std::thread> pool;
    while(jobs-->0) pool.emplace_back([&]{
        for(int m=claim++;m<=end;m=claim++){
            if(!run<16>(m))std::exit(1);
            std::printf("m=%d checked %d pairs\n",m,m*(m-1)/2);
            std::fflush(stdout);
        }
    });
    for(auto& t:pool)t.join();
}
