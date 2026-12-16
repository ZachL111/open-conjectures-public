// Integer step functions for the G2 signed factorials. Hyperbolic and
// logarithmic tables from the super Narayana paper (as in ../wz-dixon).
#define TABLES_ONLY
#include "../super-narayana/unimodality/c2/large/compact.cpp"
constexpr int B=100000; // Units for the scaled factorial arguments.
constexpr int H=B/Z;
constexpr ZI base=Z*S;
ZI Lp[N+1],Up[N+1];
int issue[4]; ZI gap;
long long boxes;
void primitives(int delta){
    deque<int> q,r;
    for(int i=N-1;i>=0;--i){
        while(!q.empty()&&low[q.back()]>=low[i])q.pop_back();
        while(!r.empty()&&high[r.back()]<=high[i])r.pop_back();
        q.push_back(i);r.push_back(i);
        if(q.front()>i+delta)q.pop_front();
        if(r.front()>i+delta)r.pop_front();
        Lp[i+1]=i+delta>=N?0:max(ZI(0),low[q.front()]);
        Up[i+1]=max(i+delta>=N?S/4000000:0,high[r.front()]);
    }
    for(int i=0;i<N;++i){Lp[i+1]+=Lp[i];Up[i+1]+=Up[i];}
}
ZI lower(int x){
    if(x>=H*N)return Lp[N];
    int i=x/H;
    return Lp[i]+(Lp[i+1]-Lp[i])*(x%H)/H;
}
ZI upper(int x){
    if(x>=H*N)return Up[N]+base/4000000;
    int i=x/H;
    return Up[i]+((Up[i+1]-Up[i])*(x%H)+H-1)/H;
}
// m/M in [a,A], n/M in [b,C], u in [lo,hi]. All scaled by B.
bool tile(int a,int A,int b,int C,int lo,int hi,int goal,bool sector){
    if(A+C<lo||a+b>hi)return true;
    int u=min(A+C,hi);
    ZI drop=lower(a)+2*lower(b)+lower(max(a+b,lo))+lower(max(a+b,lo)+b)+lower(2*max(a+b,lo)+b)
        -upper(2*A)-upper(2*C)-upper(3*C)-upper(3*u);
    ZI cost;
    if(sector){
        // (1/3 + 1/(8*240) + goal/1000 - ab/2 - ab^2/3) * base
        cost=ZI((Wide(641)*base+1919)/1920)+goal*(base/1000)
             -ZI(Wide(base)*a*b*(3*B+2*b)/(6LL*B*B*B));
    }else{
        Wide t=Wide(100)*max(240*B,25*u);
        cost=ZI((Wide(base)*goal*u+t-1)/t);
    }
    if(drop>=cost){++boxes;return true;}
    if(A-a>=C-b&&A-a>1){
        int m=(a+A)/2;
        return tile(a,m,b,C,lo,hi,goal,sector)&&tile(m,A,b,C,lo,hi,goal,sector);
    }
    if(C-b>1){
        int m=(b+C)/2;
        return tile(a,A,b,m,lo,hi,goal,sector)&&tile(a,A,m,C,lo,hi,goal,sector);
    }
    issue[0]=a;issue[1]=A;issue[2]=b;issue[3]=C;gap=cost-drop;
    return false;
}
bool band(int w,int v,int u0,int goal){
    profile(w,v,0);
    if(!u0){
        primitives(5);
        return tile(0,B,0,B,B,B,goal,true);
    }
    int lo=u0*B;
    for(int hi:{120000,160000,200000,260000,320000,400000,500000,600000,800000,960000,3200000}){
        if(hi<=lo)continue;
        primitives(min(40,(hi+23999)/24000));
        if(!tile(0,min(hi,16*B),0,min(hi,16*B),lo,hi,goal,false))return false;
        lo=hi;
    }
    return true;
}
int split(int a,int b,int u,int g){
    if(band(a,b,u,g))return 1;
    if(b-a<=1){
        printf("fail w=%d a=%d A=%d b=%d C=%d gap=%lld\n",a,issue[0],issue[1],issue[2],issue[3],gap);
        return -1;
    }
    int m=(a+b)/2,x=split(a,m,u,g);
    if(x<0)return -1;
    int y=split(m,b,u,g);
    return y<0?-1:x+y;
}
int main(){
    tables();
    bool ok=true;
    for(auto row:vector<vector<int>>{{30,35,3,305},{35,40,2,380},{40,50,2,480},
            {50,60,2,740},{60,70,1,420},{70,80,1,590},{80,100,1,740},
            {100,150,1,1000},{150,300,1,1150},{300,1600,1,1400},
            {175,1600,0,120}}){
        boxes=0;
        int x=split(row[0]*1000,row[1]*1000,row[2],row[3]);
        printf("w%d..%d u%d g%d parts%d boxes%lld\n",row[0],row[1],row[2],row[3],x,boxes);
        if(x<0)ok=false;
        fflush(stdout);
    }
    return !ok;
}
