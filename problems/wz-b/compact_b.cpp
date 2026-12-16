// Integer profile reused from the super Narayana work.
#define TABLES_ONLY
#include "../super-narayana/unimodality/c2/large/compact.cpp"
constexpr int T2=2*N,Tree=32768;
constexpr ZI tail=Z*S/10000;
ZI P[T2+1],R[T2+1];
// Lower bound on P(beta), lower and upper bounds on H(gamma).
struct Node{
    ZI p,h,top;
};
Node combine(Node a,Node b){
    return {min(a.p,b.p),min(a.h,b.h),max(a.top,b.top)};
}
Node tree[2*Tree];
Node get(int a,int b){
    a=min(T2,a)+Tree;b=min(T2,b)+Tree;
    Node t={100*Z*S,100*Z*S,-100*Z*S};
    for(;a<=b;a/=2,b/=2){
        if(a&1)t=combine(t,tree[a++]);
        if(!(b&1))t=combine(t,tree[b--]);
    }
    return t;
}
void build(int delta,int h){
    for(int i=0;i<N;++i){
        ZI a=low[i],b=high[i];
        for(int j=i+1;j<=i+delta;++j){
            a=min(a,j<N?low[j]:-S/20000);
            b=max(b,j<N?high[j]:S/4000000);
        }
        P[2*i+1]=P[2*i]+a;P[2*i+2]=P[2*i+1]+a;
        R[2*i+1]=R[2*i]+b;R[2*i+2]=R[2*i+1]+b;
    }
    for(int i=0;i<Tree;++i){
        int x=min(T2,i),y=min(T2,2*x);
        tree[Tree+i]={P[x]-min(2*Z,x)*h*(S/1000)-(x==T2?2*tail:0),
            P[y]-P[x]-(y==T2?2*tail:0),R[y]-R[x]+(y==T2?2*tail:0)};
    }
    for(int i=Tree-1;i>0;--i)tree[i]=combine(tree[2*i],tree[2*i+1]);
}
int weakest,wx,wy;
bool testBox(int a,int b,int c,int d,int u0,int u1){
    if(b+d<u0||a+c>u1)return true;
    if(get(a,b).p+get(c,d).h>=get(max(a+c,u0),min(b+d,u1)).top)return true;
    if(b-a==1&&d-c==1){wx=a;wy=c;return false;}
    if(b-a>=d-c){
        int x=(a+b)/2;
        return testBox(a,x,c,d,u0,u1)&&testBox(x,b,c,d,u0,u1);
    }
    int y=(c+d)/2;
    return testBox(a,b,c,y,u0,u1)&&testBox(a,b,y,d,u0,u1);
}
bool cell(int w,int v,int c,int h){
    profile(w,v,c);
    ZI a=*min_element(low,low+100)-h*(S/1000);
    if(a<S/10000){weakest=1;return false;}
    for(int i=900;i<N;++i){
        ZI b=S/4000000;
        for(int j=2*i-2;j<=2*i+1&&j<N;++j)b=max(b,high[j]);
        if(a+low[i]<2*b){weakest=2;wx=i;return false;}
    }
    int prev=2*Z;
    for(int rad:{4,10,25}){
        int end=rad==25?2*T2:1200*rad;
        build(rad,h);
        if(!testBox(200,min(end,T2),0,min(end,T2),prev,end)){weakest=rad;return false;}
        prev=end;
    }
    return true;
}
int split(int w,int v,int c,int h){
    if(cell(w,v,c,h))return 1;
    if(v-w<=1){
        printf("fail w%d c%d h%d type%d x%d y%d\n",w,c,h,weakest,wx,wy);
        return -1;
    }
    int u=(w+v)/2,x=split(w,u,c,h);
    if(x<0)return x;
    int y=split(u,v,c,h);
    return y<0?y:x+y;
}
bool centered(int w,int v){
    profile(w,v,0);
    build(2,0);
    for(int i=500;i<2000;++i){
        ZI variance=ZI((Wide(2*Z)*S*(i+1)*(28020000LL-14000LL*i+2LL*i*i)+191999999999LL)/192000000000LL);
        if(get(i,i+1).p+get(1999-i,2000-i).h<get(2000,2000).top+variance+2*Z*8*(S/100)){
            wx=i;
            return false;
        }
    }
    return true;
}
int centerSplit(int w,int v){
    if(centered(w,v))return 1;
    if(v-w<=1){
        printf("fail circle %d %d\n",w,wx);
        exit(1);
    }
    int x=(w+v)/2;
    return centerSplit(w,x)+centerSplit(x,v);
}
int main(){
    tables();
    bool ok=true;
    for(auto row:vector<vector<int>>{
        {30,50,340,0},{50,70,270,0},{70,80,230,0},{80,100,190,0},
        {100,125,175,12},{125,150,200,25},{150,200,210,55},{200,250,210,80},
        {250,300,200,120},{300,400,160,300},{400,800,140,400},{800,1600,80,380}}){
        int t=split(row[0]*1000,row[1]*1000,row[2],row[3]);
        printf("range %d..%d c%d h%d cells%d\n",row[0],row[1],row[2],row[3],t);
        if(t<0)ok=false;
        fflush(stdout);
    }
    printf("centered cells %d\n",centerSplit(250000,1600000));
    return !ok;
}
