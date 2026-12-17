// 1777902 <= p6 <= 1783500, with finite q upper endpoint below 20 billion.
#define MIDDLE
#define TESTING
#include "far.cpp"
struct Job {State t; W x,y;D A,B;L lo,hi;int id;};
int main(){
    auto primes=sieve(cutoff);
    auto first=lower_bound(primes.begin(),primes.end(),1777902);
    L last=0;
    vector<Job> jobs;
    Stats total[12];L high[12]={},bad[12]={};
    int id=-1;
    for(L a:{10,12,46})for(L b:{10,36})for(L c:{6,22}){
        ++id;
        State base;
        base.add(3,10,false);base.add(7,a,a==46);base.add(17,2,false);
        base.add(19,b,b==36);base.add(53,c,c==22);
        for(auto ptr=first;ptr!=primes.end();++ptr){
            L p=*ptr;++total[id].seen;
            for(L exp:{2,4}){
                if(exp==2){
                    Z J=Z(p)*p+p+1;
                    if(J%5==0 || J%9==0 || gcd(J,base.m)>3)continue;
                    Z v=(J%3==0)?Z(J/3):J;
                    if(mpz_si_kronecker(-30,v.get_mpz_t())!=1)continue;
                }
                State t=base;t.add(p,exp,exp==4);
                Z d=2*t.m-t.s,dd=2*t.g-t.h;
                if(d<=0){++bad[id];continue;}
                if(dd<=0){++high[id];continue;}
                Z lo=t.s/d+1, hi=(4*t.g-1)/dd;
                if(hi>=qmax){++high[id];continue;}
                if(lo<=p)lo=p+1;
                if(lo>hi)continue;
                Z a0=(t.m<<(frac+1))/d,b0=(t.g<<(frac+1))/dd+1;
                W x=scale(a0),y=scale(b0);
                assert(y>x && x>=H && (y-x)<H/1024 && y<H*upperA);
                D A=ldexp(a0.get_d(),-frac),B=nextafter(ldexp(b0.get_d(),-frac),INFINITY);
                ++total[id].jobs;
                last=max(last,hi.get_si());
                jobs.push_back({t,x,y,A,B,lo.get_si(),hi.get_si(),id});
            }
        }
    }
    cout<<"jobs "<<jobs.size()<<" last "<<last<<endl;
    constexpr L N=1<<20;
    #pragma omp parallel
    {
        Stats count[12];
        assert(fegetround()==FE_TONEAREST);
        vector<unsigned char> flags(N);
        vector<D> qs;
        qs.reserve(N/5);
        #pragma omp for schedule(dynamic,1)
        for(L start=1;start<=last;start+=2*N){
            const L stop=min(start+2*N-2,last);
            if(none_of(jobs.begin(),jobs.end(),[&](auto &j){return j.lo<=stop && start<=j.hi;}))continue;
            fill(flags.begin(),flags.end(),0);
            for(L p:primes){
                if(p*p>stop)break;
                L v=max(p*p,(start+p-1)/p*p);if(v%2==0)v+=p;
                for(L k=(v-start)/2;k<N;k+=p)flags[k]=1;
            }
            qs.clear();
            for(L k=0;k<N;++k)if(!flags[k] && start+2*k>=3 && start+2*k<=stop)qs.push_back(start+2*k);
            if(qs.empty())continue;
            for(auto& j:jobs)if(j.lo<=stop && start<=j.hi){
                auto begin=lower_bound(qs.begin(),qs.end(),j.lo);
                auto end=upper_bound(begin,qs.end(),j.hi);
                scan({j.t,j.x,j.y,j.A,j.B},qs.data()+(begin-qs.begin()),qs.data()+(end-qs.begin()),count[j.id]);
            }
        }
        #pragma omp critical
        for(int i=0;i<12;++i)total[i].merge(count[i]);
    }
    for(int i=0;i<12;++i){
        cout<<i<<" deficient-fail "<<bad[i]<<" delegated "<<high[i]<<" ";total[i].print(cout);
    }
}
