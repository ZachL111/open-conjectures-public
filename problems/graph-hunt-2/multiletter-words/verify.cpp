// Independent integer verifier for the finite interval certificate.
// Reads one preorder tree per initial state per required word.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>

#include <set>
constexpr int n=4, dim=60, grid=1<<24;
using Vec=std::array<int,n>;
using Box=std::array<int,dim>;
using std::string;

void require(bool condition) {
    if(!condition) {
        std::cerr<<"Certificate rejected\n";
        std::exit(1);
    }
}

bool deterministic(const string &w, int d) {
    for(int lead=0;lead<d;lead++) {
        bool ok=true;
        for(int j=d;j<int(w.size());j++)
            if(w[j]!=w[lead+(j-lead)%(d-lead)]) {ok=false;break;}
        if(ok)return true;
    }
    return false;
}

using WordSet = std::set<std::pair<int,string>>;
WordSet enumerate(int d) {
    WordSet result;
    for(int code=0;code<(d==3?27:256);code++) {
        int r=code;
        string first(d,'0');
        for(char &bit:first) {bit+=r%d;r/=d;}
        int top=-1;
        bool canonical=true;
        for(char bit:first) {
            if(bit-'0'>top+1)canonical=false;
            top=std::max(top,bit-'0');
        }
        if(!canonical)continue;
        for(int lead=0;lead<d;lead++) {
            string route=first;
            for(int m=d;m<d*d;m++) {
                char expected=route[lead+(m-lead)%(d-lead)];
                for(int last=0;last<=top+1;last++) {
                    if(last==expected-'0')continue;
                    string w=route+char('0'+last);
                    if(deterministic(w,d))continue;
                    bool reduced=false;
                    for(int mask=1;mask<(1<<(d+1));mask++) {
                        string image=w;
                        for(char &bit:image)bit=char('0'+((mask>>(bit-'0'))&1));
                        if(!deterministic(image,d)){reduced=true;break;}
                    }
                    if(!reduced)result.emplace(m+1,w);
                }
                route+=expected;
            }
        }
    }
    return result;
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
            int r=3*n+n*(bit*n+i);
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
            int emission=hi[bit*n+i];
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
        require(int64_t(256)*p<int64_t(grid)*81);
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
        if(j<3*n) {
            // Intersect emission intervals with the row equations,
            // order the zero probabilities, and propagate again.
            for(int pass=0;pass<2;pass++) {
                for(int i=0;i<n;i++)for(int c=0;c<3;c++) {
                    int k=c*n+i,l=grid,h=grid;
                    for(int r=0;r<3;r++)if(r!=c) {
                        l-=b[r*n+i];h-=a[r*n+i];
                    }
                    a[k]=std::max(a[k],l);
                    b[k]=std::min(b[k],h);
                    require(a[k]<=b[k]);
                }
                for(int i=0;i<n;i++)for(int t=i+1;t<n;t++) {
                    a[i]=std::max(a[i],a[t]);
                    b[t]=std::min(b[i],b[t]);
                }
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
#ifdef SPARE_WORDS
    // Three ternary subwords from the one-spare-state reduction.
    WordSet words{{5,"00112"}, {5,"01012"}, {7,"0110112"}};
#else
    require(enumerate(3)==WordSet{{5,"01202"}});
    WordSet words=enumerate(4);
    require(words.erase({6,"012303"})==1 && words.erase({6,"012313"})==1);
#endif
    for(auto [len,w]:words) {
        require(w.find_first_not_of("012")==string::npos);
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
