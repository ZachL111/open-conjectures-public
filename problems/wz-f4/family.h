// Adapted from ../wz-partitions/family.h.
#include <cstdio>
#include <array>
#include <cstdlib>
#include <vector>
struct Shape{
    int K=6,L,M;
    std::vector<std::array<int,3>> endpoints;
    void read(){
        if(std::scanf("%d%d",&L,&M)!=2)std::abort();
        for(int k=0;k<24;++k){
            int a,b,d;
            if(std::scanf("%d%d%d",&a,&b,&d)!=3)std::abort();
            endpoints.push_back({a,b,d});
        }
    }
    int u(int x,int y)const{return K*(x+y);}
};
std::vector<Shape> shapes(1);
void read_shapes(){for(auto& s:shapes)s.read();}
