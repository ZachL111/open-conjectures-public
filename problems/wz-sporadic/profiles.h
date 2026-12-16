#include <cstdio>
#include <vector>
#include <cstdlib>

struct Shape {
    int id,A;
    std::vector<int> c;
};
std::vector<Shape> shapes(52);
void read_shapes(){
    for(auto& s:shapes){
        if(std::scanf("%d%d",&s.id,&s.A)!=2)std::abort();
        s.c.resize(s.A+2);
        for(int i=1;i<=s.A;++i)if(std::scanf("%d",&s.c[i])!=1)std::abort();
    }
}
