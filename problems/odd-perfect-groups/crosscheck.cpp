#ifdef NDEBUG
#error Assertions are required
#endif
#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
constexpr U X=1U<<30,K=100000,S=10000000000000ULL;
U modpow(U x,U n,U p){U r=1;for(;n;n/=2,x=x*x%p)if(n&1)r=r*x%p;return r;}
// Independent finite check. A full Eratosthenes sieve identifies primes.
// Compute modular roots by exponentiation and process q in descending order.
U ut(U p) {
    return 3 + (S-1)/p + (S-1)/(2*p*p) +
           (p>K ? 0 : (S-1)/(3*p*p*(p-1)));
}
int main(){
 vector<bool> composite(X/2,false);for(U p=3;p*p<X;p+=2)if(!composite[p/2])for(U j=p*p;j<X;j+=2*p) composite[j/2]=true;
 vector<pair<U,U>> pairs;
 vector<U> L={7,11,13,17,19,23};
 vector<vector<U>> scores(6,vector<U>(K+1));
 for(U q=K-1;q>5;q-=2)if(!composite[q/2]&&q%3==1){
   U w=1;for(U i=2;w==1;i++)w=modpow(i,(q-1)/3,q);
   pairs.emplace_back(q,w);pairs.emplace_back(q,w*w%q);
   for(int k=0;k<6;k++)if(L[k]<=q)scores[k][q]=ut(q);
 }
 U B=1<<19;
 vector<U> hi(B),rem(B),lo(B);
 for(U base=0;base<X;base+=B){
  for(U i=0;i<B;i++) if((base+i)%6==5 && !composite[(base+i)/2]){
    U x=base+i; rem[i]=x*(x+1)+1;hi[i]=0;lo[i]=X;
  }else rem[i]=0;
  for(auto [q,w]:pairs){
   U i=(q+w-base%q)%q;
   for(;i<B;i+=q)if(rem[i]){
     if(!hi[i])hi[i]=q;
     lo[i]=q;
     assert(rem[i]%q==0);while(rem[i]%q==0)rem[i]/=q;
   }
  }
  for(U i=0;i<B;i++)if(rem[i]){
    U x=base+i;
    for(int k=0;k<6;k++)if(x>=L[k]){
      if(lo[i]<L[k]){if(x<=K)scores[k][x]+=ut(x);}
      else if(rem[i]==1)scores[k][hi[i]]+=ut(x);
    }
  }
 }
 for(int k=0;k<6;k++){
  cout<<"minimum "<<L[k]<<endl;
  vector<pair<U,U>> vals;for(U q=5;q<=K;q++)vals.emplace_back(scores[k][q],q);
  sort(vals.rbegin(),vals.rend());U sum=0;
  for(int i=0;i<45;i++){sum+=vals[i].first;cout<<i+1<<" "<<vals[i].second<<" "<<vals[i].first<<" "<<sum<<endl;}
 }
}
