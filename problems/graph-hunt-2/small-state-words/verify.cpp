// Independent integer verifier for the finite interval certificate.
// Reads one preorder tree per initial state per required word.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>

#if STATES != 3 && STATES != 4
#error Compile with -DSTATES=3 or -DSTATES=4
#endif
constexpr int n=STATES, dim=n+2*n*n, grid=1<<24;
using Vec=std::array<int,n>;
using Box=std::array<int,dim>;
using std::string;

void require(bool condition) {
    if(!condition) {
        std::cerr<<"Certificate rejected\n";
        std::exit(1);
    }
}

bool deterministic(const string &w) {
    // Simulate all possible stem lengths for a path of n states.
    for(int lead=0;lead<n;lead++) {
        bool ok=true;
        for(int j=n;j<int(w.size());j++)
            if(w[j]!=w[lead+(j-lead)%(n-lead)]) {ok=false;break;}
        if(ok)return true;
    }
    return false;
}

bool needed(const string &w) {
    if(deterministic(w)||!deterministic(w.substr(0,w.size()-1)))return false;
    if(w==string(n-1,'0')+"1"+string(n,'0'))return false;
    // Exclude a terminal defect following n copies of a period.
    for(int p=1;p<=n;p++) {
        int offset=int(w.size())-1-n*p;
        if(offset<0||w.back()==w[offset])continue;
        bool periodic=true;
        for(int j=offset+p;j<int(w.size())-1;j++)
            if(w[j]!=w[j-p]){periodic=false;break;}
        if(periodic)return false;
    }
    return true;
}

int ceiling(int64_t a) {
    return int((a+grid-1)/grid);
}

int probability(const string &w,int initial,const Box &lo,const Box &hi) {
    Vec suffix;
    suffix.fill(grid);
    for(auto it=w.rbegin();it!=w.rend();++it) {
        int bit=*it-'0';
        Vec order,values;
        for(int j=0;j<n;j++)order[j]=j;
        std::sort(order.begin(),order.end(),[&](int a,int b){return suffix[a]>suffix[b];});
        for(int i=0;i<n;i++) {
            int r=n+n*(bit*n+i);
            // Abel summation. A prefix of destinations gets at most its
            // own upper sum and at most one minus the lower sum outside.
            int lower_outside=0,upper_inside=0;
            for(int j=0;j<n;j++)lower_outside+=lo[r+j];
            int64_t cap=int64_t(grid)*suffix[order.back()];
            for(int k=0;k+1<n;k++) {
                int j=order[k];
                lower_outside-=lo[r+j];
                upper_inside+=hi[r+j];
                cap+=int64_t(std::min(upper_inside,grid-lower_outside))*
                     (suffix[j]-suffix[order[k+1]]);
            }
            int emission=bit==0?hi[i]:grid-lo[i];
            values[i]=ceiling(int64_t(emission)*ceiling(cap));
        }
        suffix=values;
    }
    return suffix[initial];
}

uint64_t leaves=0;
int maxdepth=0;
void visit(const string &w,int start,const Box &lo,const Box &hi,int depth) {
    require(depth<=dim*24);
    int token=std::cin.get();
    if(token=='.') {
        int p=probability(w,start,lo,hi);
        if(n==3)require(int64_t(256)*p<int64_t(grid)*81);
        else require(int64_t(3125)*p<int64_t(grid)*1024);
        ++leaves;
        maxdepth=std::max(maxdepth,depth);
        return;
    }
    int j=token-'A';
    require(0<=j && j<dim && hi[j]-lo[j]>=2);
    int mid=(hi[j]+lo[j])/2;
    for(int half=0;half<2;half++) {
        Box a=lo,b=hi;
        if(half==0)b[j]=mid;
        else a[j]=mid;
        if(j<n) {
            for(int i=0;i<n;i++) {
                if(i<j)a[i]=std::max(a[i],a[j]);
                if(i>j)b[i]=std::min(b[i],b[j]);
                require(a[i]<=b[i]);
            }
        } else {
            int first=(j/n)*n;
            const Box x=a,y=b;
            for(int i=first;i<first+n;i++) {
                int l=grid,h=grid;
                for(int k=first;k<first+n;k++)if(k!=i){l-=y[k];h-=x[k];}
                a[i]=std::max(a[i],l);
                b[i]=std::min(b[i],h);
                require(a[i]<=b[i]);
            }
        }
        visit(w,start,a,b,depth+1);
    }
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    Box lo={},hi;
    hi.fill(grid);
    uint64_t total=0;
    int cases=0;
    for(int len=n+1;len<=n*n;len++)for(int v=0;v<(1<<(len-1));v++) {
        string w(len,'0');
        for(int bit=0;bit<len;bit++)if(v&(1<<bit))w[len-1-bit]='1';
        if(!needed(w))continue;
        leaves=0;
        maxdepth=0;
        for(int start=0;start<n;start++)visit(w,start,lo,hi,0);
        total+=leaves;
        ++cases;
        std::cout<<w<<' '<<leaves<<' '<<maxdepth<<std::endl;
    }
    require(std::cin.get()==std::char_traits<char>::eof());
    std::cout<<"Verified "<<cases<<" words and "<<total<<" terminal boxes.\n";
}
