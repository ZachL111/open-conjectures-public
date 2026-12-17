// Independent small-scale trial division checks of the product and remainder trees.
#define main search_entry
#include "batch.cpp"
#undef main
int main(){
    e=7;n=90;
    init();
    L expected=0,total=0;
    for(L a:{3079L,3571L,4073L,4096L,7517L,8161L,16363L}){
        L b=a+2000;
        vector<Z> xs;
        const auto start=lower_bound(primes.begin(),primes.end(),a);
        for(L i=0;i<64;i++){
            L p=start[i-3],q=start[2*i+1];
            // More than one eligible prime, squares, duplicates and rejected lifts.
            for(L x:{p*q,p*p,q*q,p*q,1L,21L}){
                xs.push_back(x);
                ++total;
                for(L h:primes){
                    if(h>b)break;
                    if(h>=a&&x%h==0)++expected;
                }
            }
        }
        trial(1,1,a,b,xs);
    }
    for(auto &[a,ts]:groups)batch(a,ts);
    assert(hits==expected&&active==total);
    cout<<"Batch controls "<<total<<" lifts and "<<hits<<" hits matched direct division"<<endl;
}
