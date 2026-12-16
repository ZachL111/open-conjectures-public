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
Total envelope(const Shape& s,int x,int y,int w,int h,bool upper,bool higher){
    pair<int,int> a[7];
    int k=0;
    for(auto [r,t,d]:s.endpoints){
        bool hi=(d>0)==upper;
        a[k++]={min(cut,r*(hi?w:x)+t*(hi?h:y)),d};
    }
    sort(a,a+k,greater<pair<int,int>>());
    int prev=cut,c=0;
    ZI E=-Z*S/10000,m3=4*S*Z/1000,m4=4*S*Z/50;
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
bool cell(const Shape& s,int x,int y,int w,int h,int u0,int u1,int E0){
    if(s.kind!='B'&&w<y)return true;
    if(s.u(x,y)>u1||s.u(w,h)<u0)return true;
    bool high=u0==6*Q;
    int u=min(u1,s.u(w,h));
    ZI d=max(ZI(s.K)*s.L*Q,16LL*u);
    auto neg=envelope(s,x,y,w,h,false,high);
    auto pos=high?envelope(s,x,y,w,h,true,high):neg;
    ZI F=u>=cut?0:flow[(u+99)/100];
    ZI E=neg.E-ZI(Wide(4)*Z*(S-F)*u/d+1);
    ZI m3=max(neg.F3,pos.F3);
    ZI m4=max(neg.F4,pos.F4)+ZI(Wide(80)*Z*S*u/d+1);
    ++checks;
    if(Wide(E)*d>=Wide(E0)*Z*S*u&&(!high||(100*m3<=6*155*E&&100*m4<=24*140*E)))return true;
    if(w-x<=1&&h-y<=1){
        printf("fail %d%c x%d y%d u%d E%lld f3%lld f4%lld\n",s.id,s.kind,x,y,u,E,m3,m4);
        return false;
    }
    if((w-x)>=(h-y)*(s.kind=='B'?s.K-1:1)&&w-x>1||h-y<=1){
        int r=(x+w)/2;
        return cell(s,x,y,r,h,u0,u1,E0)&&cell(s,r,y,w,h,u0,u1,E0);
    }
    int r=(y+h)/2;
    return cell(s,x,y,w,r,u0,u1,E0)&&cell(s,x,r,w,h,u0,u1,E0);
}
int main(){
    tables();integrate();read_shapes();bool ok=true;
    for(auto row:vector<vector<int>>{{2,4,10},{4,6,32},{6,2400,35}}){
        checks=0;
        for(auto& s:shapes){
            int w=min(cut,(row[1]*Q+s.K-1)/s.K);
            int h=s.kind=='B'?min(cut,(row[1]*Q+s.K*(s.K-1)-1)/(s.K*(s.K-1))):w;
            if(!cell(s,0,0,w,h,row[0]*Q,row[1]*Q,row[2]))ok=false;
        }
        printf("u%d..%d E%d checks%lld\n",row[0],row[1],row[2],checks);fflush(stdout);
    }
    return !ok;
}
