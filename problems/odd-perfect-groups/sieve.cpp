// Generate integer upper bounds for the prime groups in the paper.
#include <cassert>
#include <cstdint>
#include <vector>
#include <iostream>
#include <algorithm>
#include <array>
#ifdef NDEBUG
#error Keep verification checks enabled.
#endif
using namespace std;
using U=uint64_t;
constexpr U scale=10000000000000ULL, K=100000, X=U(1)<<30, B=1<<18;
// -log(1-1/p) <= 1/p+1/(2p^2)+1/(3p^2(p-1)).
U up(U p) {
    auto ceildiv=[](U a,U b){return (a+b-1)/b;};
    return ceildiv(scale,p)+ceildiv(scale,2*p*p)+
        (p>100000 ? 1 : ceildiv(scale,3*p*p*(p-1)));
}
int main(){
    vector<U> primes;
    vector<bool> comp(K+1);
    for(U p=2;p<=K;p++)if(!comp[p]){
        primes.push_back(p);
        for(U i=p*p;i<=K;i+=p)comp[i]=1;
    }
    vector<array<U,3>> roots;
    for(U p:primes)if(p%3==1){
        // x=6i+5. A quadratic has at most two roots mod p.
        size_t n=roots.size();
        for(U i=0;i<p;i++){
            U x=6*i+5;
            if((x*x+x+1)%p==0) roots.push_back({p,i,0});
            if(roots.size()==n+2)break;
        }
        assert(roots.size()==n+2);
    }
    for(U p:primes)if(p>=5 && p*p<=X){
        U x=p*p;while(x%6!=5)x+=p;
        roots.push_back({p,(x-5)/6,1});
    }
    vector<U> res(B),lo(B),hi(B);
    const U starts[]={7,11,13,17,19,23};
    vector<vector<U>> weight(size(starts),vector<U>(K+1));
    for(U k=0;k<size(starts);k++)
       for(U p:primes)if(p>=starts[k] && p%3==1)weight[k][p]=up(p);
    for(U l=0;l*6+5<X;l+=B){
        for(U i=0;i<B;i++){
            U x=(l+i)*6+5;
            res[i]=x*x+x+1;lo[i]=hi[i]=0;
        }
        for(auto [p,r,mark]:roots){
            U j=(l>r)? (r+p-l%p)%p:r-l;
            for(;j<B;j+=p){
                if(mark){res[j]=0;continue;}
                assert(res[j]%p==0);
                do res[j]/=p;while(res[j]%p==0);
                if(!lo[j])lo[j]=p;
                hi[j]=p;
            }
        }
        for(U i=0;i<B;i++){
            U x=(l+i)*6+5;
            if(x>=X || !res[i])continue;
            for(U k=0;k<size(starts);k++){
                if(x<starts[k])continue;
                if(lo[i] && lo[i]<starts[k]) {
                    if(x<=K)weight[k][x]=up(x);
                } else if(res[i]==1){
                    assert(hi[i] && hi[i]<=K);
                    weight[k][hi[i]]+=up(x);
                }
            }
        }
    }
    for(U k=0;k<size(starts);k++){
        vector<pair<U,U>> table;
        for(U q=0;q<=K;q++) if(weight[k][q])table.push_back({weight[k][q],q});
        sort(table.rbegin(),table.rend());
        U sum=0;
        cout<<"minimum "<<starts[k]<<"\n";
        for(U i=0;i<45;i++) {
            auto [w,q]=table[i];sum+=w;
            cout<<i+1<<" "<<q<<" "<<w<<" "<<sum<<"\n";
        }
    }
}
