// Reuse the profile and suffix maxima from the super Narayana work.
#define TABLES_ONLY
#include "../super-narayana/unimodality/c2/large/compact.cpp"
ZI LP[N+1],TP[N+1];
void cumulative(int delta){
    deque<int> q;
    for(int i=N-1;i>=0;--i){
        while(!q.empty()&&low[q.back()]>=low[i])q.pop_back();
        q.push_back(i);
        if(q.front()>i+delta)q.pop_front();
        LP[i+1]=i+delta>=N?0:max(0LL,low[q.front()]);
    }
    for(int i=0;i<N;++i){
        LP[i+1]+=LP[i];TP[i+1]=TP[i]+bound[i];
    }
}
int issue;
bool box(int w,int v,int u0,int g){
    profile(w,v,0);
    int a=u0;
    for(int b:{650,1000,1200,1600,2000,2600,3200,4000,5000,6000,8000,N}){
        if(a>b)continue;
        cumulative(min(40,(b+199)/200));
        for(int i=a;i<=b;++i){
            int x=min(i+1,b);
            if(u0<1000&&ZI(v)*x<(g==184?2LL*W*Z:15LL*W*Z/10))continue;
            int y=min(N,2*x);
            ZI loss=LP[i]-TP[y]+TP[i]-(y==N?Z*S/4000000:0);
            if(u0<1000){
                if(loss<ZI(g)*(g==184?Z:x)*S/1000){issue=i;return false;}
            }else if(Wide(loss)*max(200*Z,25*x)<Wide(g)*Z*S*x/100){
                issue=i;return false;
            }
        }
        if(u0<1000&&b>=(g==184?650:1000))break;
        a=b;
    }
    return true;
}
int split(int w,int v,int u0,int g){
    if(box(w,v,u0,g))return 1;
    if(v-w<=1){printf("fail w%d u%d g%d\n",w,issue,g);return -1;}
    int t=(w+v)/2,x=split(w,t,u0,g);
    if(x<0)return x;
    int y=split(t,v,u0,g);
    return y<0?y:x+y;
}
int main(){
    tables();
    bool ok=true;
    for(auto row:vector<vector<int>>{{30,35,3000,305},{35,40,2000,380},{40,50,2000,480},
        {50,60,2000,740},{60,70,1000,420},{70,80,1000,590},{80,100,1000,740},
        {100,150,1000,1000},{150,300,1000,1150},{300,1600,1000,1400},
        {150,1600,333,120},{200,1600,650,184}}){
        int x=split(row[0]*1000,row[1]*1000,row[2],row[3]);
        printf("range %d..%d u%d g%d boxes%d\n",row[0],row[1],row[2],row[3],x);
        if(x<0)ok=false;
        fflush(stdout);
    }
    return !ok;
}
