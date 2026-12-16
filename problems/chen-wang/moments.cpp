// Adapted from ../wz-f4/moments.cpp.
#define TABLES_ONLY
#include "../super-narayana/unimodality/c2/large/compact.cpp"
#include "family.h"
#include <functional>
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
constexpr int Q=100000,cut=16*Q;
struct Total{ZI E,F3,F4;};
Total envelope(const Shape& s,const Box& box,bool upper,bool higher){
    pair<int,int> a[24];
    int k=0;
    for(auto [r,t,b,d]:s.endpoints){
        bool hi=(d>0)==upper;
        a[k++]={min(cut,r*(hi?box.y[0]:box.x[0])+t*(hi?box.y[1]:box.x[1])+b*(hi?box.y[2]:box.x[2])),d};
    }
    sort(a,a+k,greater<pair<int,int>>());
    int prev=cut,c=0;
    ZI E=-3*Z*S/10000,m3=4*S*Z/1000,m4=4*S*Z/50;
    for(int j=0;j<=k;++j){
        int e=j==k?0:a[j].first;
        if(c&&!upper){
            ZI *tab=c>0?F2:G2;
            E+=c*(V(tab,prev,c<0)-V(tab,e,c>0));
        }
        if(higher&&c*(upper?1:-1)>0){
            m3+=abs(c)*(V(G3,prev,1)-V(G3,e,0));
            m4+=abs(c)*(V(G4,prev,1)-V(G4,e,0));
        }
        prev=e;
        if(j<k)c+=a[j].second;
    }
    return {E,m3,m4};
}

ZI checks=0;
bool cell(const Shape& s,const Box& box,int u0,int u1,int E0){

    if(box.invalid()||s.K*box.x[0]>u1||s.K*box.y[0]<u0)return true;
    bool high=u0==6*Q;
    int u=min(u1,s.K*box.y[0]);
    ZI d=max(ZI(s.K)*s.L*Q,12LL*u);
    auto neg=envelope(s,box,false,high);
    auto pos=high?envelope(s,box,true,high):neg;
    ZI F=u>=cut?0:flow[(u+99)/100];
    ZI E=neg.E-ZI(Wide(4)*Z*(S-F)*u/d+1);
    ZI m3=max(neg.F3,pos.F3);
    ZI m4=max(neg.F4,pos.F4)+ZI(Wide(80)*Z*S*u/d+1);
    ++checks;
    if(Wide(E)*d>=Wide(E0)*Z*S*u&&(!high||(100*m3<=6*155*E&&100*m4<=24*140*E)))return true;
    Box left=box,right=box;
    if(!box.split(left,right)){
        printf("fail x%d y%d u%d E%lld f3%lld f4%lld\n",box.x[0],box.x[1],u,E,m3,m4);
        return false;
    }
    return cell(s,left,u0,u1,E0)&&cell(s,right,u0,u1,E0);
}
int main(){
    tables();integrate();read_shapes();bool ok=true;
    for(auto row:vector<vector<int>>{{2,4,10},{4,6,32},{6,2400,35}}){
        checks=0;
        for(auto& s:shapes){
            int w=min(cut,(row[1]*Q+s.K-1)/s.K);

            if(!cell(s,Box(w),row[0]*Q,row[1]*Q,row[2]))ok=false;
        }
        printf("u%d..%d E%d checks%lld\n",row[0],row[1],row[2],checks);fflush(stdout);
    }
    return !ok;
}
