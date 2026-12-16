// Three-dimensional variant of the shape input in ../wz-f4/.
#include <cstdio>
#include <array>
#include <cstdlib>
#include <vector>
struct Shape{
    int K,L,M;
    std::vector<std::array<int,4>> endpoints;
    void read(){
        if(std::scanf("%d%d%d",&K,&L,&M)!=3)std::abort();
        for(int k=0;k<6+K;++k){
            int a,b,c,d;
            if(std::scanf("%d%d%d%d",&a,&b,&c,&d)!=4)std::abort();
            endpoints.push_back({a,b,c,d});
        }
    }
};
std::vector<Shape> shapes(2);
void read_shapes(){for(auto& s:shapes)s.read();}
struct Box {
    std::array<int,3> x,y;
    Box(int n):x{0,0,0},y{n,n,n}{}
    bool invalid()const{return y[0]<x[1]||y[1]<x[2]||y[0]<x[2];}
    int split(Box& left,Box& right)const{
        int j=0;
        for(int i=1;i<3;++i)if(y[i]-x[i]>y[j]-x[j])j=i;
        if(y[j]-x[j]<=1)return 0;
        left.y[j]=right.x[j]=(x[j]+y[j])/2;
        return 1;
    }
};
