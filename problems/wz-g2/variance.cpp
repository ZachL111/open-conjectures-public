// Integral lower bounds for the G2 variance. f table from c2.
#define TABLES_ONLY
#include "../super-narayana/unimodality/c2/large/compact.cpp"
ZI lp[N+1],up[N+1];
ZI J(int x){return lp[min(N,x)];}
ZI U(int x){return x>=N?up[N]+Z*S/10000:up[x];}
int boxes;
bool test(int a,int A,int b,int C,int u,ZI target){
    if(A+C<u)return true;
    int t=max(a+b,u);
    ZI lower=J(a)+2*J(b)+J(t)+J(t+b)+J(2*t+b)-U(2*A)-U(2*C)-U(3*C)-U(3*(A+C));
    if(lower>=target){++boxes;return true;}
    if(A-a>=C-b&&A-a>1){
        int m=(a+A)/2;
        return test(a,m,b,C,u,target)&&test(m,A,b,C,u,target);
    }
    if(C-b>1){
        int m=(b+C)/2;
        return test(a,A,b,m,u,target)&&test(a,A,m,C,u,target);
    }
    printf("failure at u%d a%d b%d lower%lld\n",u,a,b,lower);
    return false;
}
int main(){
    tables();
    for(int i=0;i<N;++i){
        lp[i+1]=lp[i]+flow[i+1];up[i+1]=up[i]+fhigh[i];
    }
    for(auto v:vector<vector<int>>{{1,226},{2,950},{3,1700},{4,2400},{6,3400}}){
        boxes=0;
        if(!test(0,N,0,N,v[0]*Z,S*v[1]))return 1;
        printf("u%d variance integral %d/1000 boxes%d\n",v[0],v[1],boxes);
    }
}
