#define TABLES_ONLY
#include "../super-narayana/unimodality/c2/large/compact.cpp"
#include "profiles.h"
ZI F2[N+1],G2[N+1],G3[N+1],G4[N+1];
void integrate(){
    for(int i=0;i<N;++i){
        ZI a=fhigh[i],b=i+1;
        F2[i+1]=F2[i]+flow[i+1];
        G2[i+1]=G2[i]+a;
        G3[i+1]=G3[i]+2*a+min(b*b*a/(6*Z*Z),b*a/Z)+1;
        G4[i+1]=G4[i]+ZI(Wide(6)*a*a/S)+b*b*a/(Z*Z)+2;
    }
}
// arguments in 10^-5
ZI V(ZI* t,int x,ZI tail){
    if(x>=N*100)return t[N]+tail;
    return t[x/100]+((t[x/100+1]-t[x/100])*(x%100)+99*int(tail>0))/100;
}
int row,px;
ZI vv,v3,v4;
bool test(const Shape& s,int x,int y,bool higher){
    int u=min(50000000,y*s.A);
    ZI d=max(140000000LL,35LL*u);
    ZI E=-ZI(Wide(3)*S*Z*u/d+1);
    ZI m3[2]={},m4[2]={};
    for(int i=1;i<=s.A;++i){
        int c=s.c[i],w=c<0;
        if(c>0)E+=c*(V(F2,i*x,0)-V(G2,(i-1)*y,S*Z/10000));
        if(c<0)E+=c*(V(G2,i*y,S*Z/10000)-V(F2,(i-1)*x,0));
        if(c&&higher){
            m3[w]+=abs(c)*(V(G3,i*y,S*Z/1000)-V(G3,(i-1)*x,1)+1);
            m4[w]+=abs(c)*(V(G4,i*y,S*Z/50)-V(G4,(i-1)*x,1)+1);
        }
    }
    ZI a3=max(m3[0],m3[1]);
    ZI a4=max(m4[0],m4[1])+ZI(Wide(60)*S*Z*u/d+1);
    if(Wide(E)*d>=Wide(higher?40:28)*Z*S*u&&100*a3<=6*132*E&&100*a4<=24*120*E)return true;
    if(y-x<=1){
        row=s.id;px=x;vv=E;v3=a3;v4=a4;
        return false;
    }
    int m=(x+y)/2;
    return test(s,x,m,higher)&&test(s,m,y,higher);
}
int main(){
    tables();integrate();read_shapes();bool ok=true;
    for(auto& s:shapes){
        if(!test(s,200000/s.A,(400000+s.A-1)/s.A,false)||
           !test(s,400000/s.A,(50000000+s.A-1)/s.A,true)){
            printf("fail row%d p%d E%lld S3%lld S4%lld\n",row,px,vv,v3,v4);
            ok=false;
        }
    }
    if(ok)printf("Moment and variance bounds passed\n");
    return !ok;
}
