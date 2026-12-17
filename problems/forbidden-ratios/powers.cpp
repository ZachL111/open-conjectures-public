// A separate check for all powers p^s, p prime <= 200.
// Only integer arithmetic and direct power sums modulo q^2.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <tuple>
#include <vector>
#ifdef NDEBUG
#error Assertions are required
#endif
using namespace std;
using U=uint64_t;
bool prime(U q) {
    if(q<2)return false;
    for(U j=2;j*j<=q;j++)if(q%j==0)return false;
    return true;
}
U power(U a,U n,U m){
    U z=1;
    while(n) {
        if(n&1)z=z*a%m;
        a=a*a%m;n>>=1;
    }
    return z;
}
bool irregular(U p,U r){
    U s=0;
    for(U x=1;x<p;x++)s=(s+power(x,r,p*p))%(p*p);
    return s==0;
}
map<tuple<U,U,U>,bool> memo;
bool helpful(U q,U t,U a){
    assert(q<=60000 && a>0 && a<q && t<q-1 && !(t&1));
    if(!t)return false;
    auto key=make_tuple(q,t,a);
    auto hit=memo.find(key);
    if(hit!=memo.end())return hit->second;
    U s=0;
    for(U x=1;x<q;x++){
        U y=power(x,t,q*q);
        if(s*a%q==y%q)return memo[key]=false;
        s=(s+y)%(q*q);
    }
    return memo[key]=(s!=0);
}
int main(){
    vector<U> primes;
    for(U q=5;q<=60000;q+=2)if(prime(q))primes.push_back(q);
    for(U p:primes) {
        if(p>200)break;
        vector<pair<U,U>> live;
        for(U r=2;r<p-1;r+=2)if(irregular(p,r)){
            for(U s=0;s<p-1;s++)live.emplace_back(s,r);
        }
        if(live.empty())continue;
        U L=p-1;
        cout<<"p="<<p<<", pairs remaining:";
        for(U b:{1,2,2,3,5,7,2,3,5,11,2,13,3}){
            assert(L<1000000000);
            vector<pair<U,U>> expanded;
            for(auto [s,r]:live)
                for(U i=0;i<b;i++)
                    for(U j=0;j<b;j++)expanded.emplace_back(s+i*L,r+j*L);
            L*=b;
            live.swap(expanded);
            for(U q:primes)if(q!=p && L%(q-1)==0) {
                auto stop=remove_if(live.begin(),live.end(),[=](auto z){
                    auto [s,r]=z;
                    return helpful(q,r%(q-1),power(p%q,s,q));
                });
                live.erase(stop,live.end());
                if(live.empty())break;
            }
            cout<<" "<<live.size();
            if(live.empty())break;
        }
        assert(live.empty());
        cout<<", final modulus "<<L<<endl;
    }
    cout<<"All prime powers with prime base through 200 excluded"<<endl;
}
