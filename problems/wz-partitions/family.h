#include <algorithm>
#include <cstdlib>
#include <vector>
#include <cstdio>
#include <array>
struct Shape{
    int id,K=1,L;
    char kind;
    std::vector<int> lambda;
    // Linear form a*x+b*y in units 1/M. The coordinate x is
    // (m-kn)/M for B, m/M for C and n/M for D. The coordinate y
    // is n/M for B and C, and m/M for D.
    std::vector<std::array<int,3>> endpoints;
    void read(){
        int n;
        if(std::scanf("%d %c%d%d",&id,&kind,&L,&n)!=4)std::abort();
        lambda.resize(n);
        for(int& r:lambda){if(std::scanf("%d",&r)!=1)std::abort();K+=r;}
        int k=K-1;
        if(kind=='B'){
            endpoints={{K,K*k,-1},{0,1,-1},{1,0,1},{0,K,1}};
            for(int v:lambda)endpoints.push_back({v,k*v,1});
        }else{
            endpoints={{K,0,-1},{0,K,-1}};
            if(kind=='C'){
                endpoints.push_back({1,k,1});endpoints.push_back({0,1,1});
                for(int v:lambda)endpoints.push_back({v,0,1});
            }else{
                endpoints.push_back({k,1,1});endpoints.push_back({1,0,1});
                for(int v:lambda)endpoints.push_back({0,v,1});
            }
        }
    }
    int u(int x,int y)const{return K*(x+(kind=='B'?(K-1)*y:0));}
};
std::vector<Shape> shapes(51);
void read_shapes(){for(auto& s:shapes)s.read();}
