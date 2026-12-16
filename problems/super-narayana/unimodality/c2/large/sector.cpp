// Circular boundary for an annular sector. Compile with -ftrapv.
#define TABLES_ONLY
#include "compact.cpp"
ZI centerLo[3*Z],centerHi[3*Z];
ZI lowerP[6*Z+1],upperP[6*Z+1];
void centerTables(){
    // tabulate log(sinhc(y/2)) + y^2/120; here y<=3.
    for(int i=0;i<3*Z;++i){
        centerLo[i]=atan2h(hyper[i]-S,hyper[i]+S)+ZI(Wide(i)*i*S/(120LL*Z*Z))-10000;
        centerHi[i]=atan2h(hyper[i+1]-S,hyper[i+1]+S)+ZI(Wide(i+1)*(i+1)*S/(120LL*Z*Z))+10000;
    }
}
bool centerTest(int w,int v,int h){
    profile(w,v,0);
    int small=min(400,int(1450LL*W/v));
    for(int i=0;i<3*Z;++i){
        low[i]+=centerLo[i];
        high[i]+=centerHi[i];
    }
    // Pointwise bound on each of two shifts if both parameters are small.
    for(int i=0;i<2*small;++i){
        ZI gap=2*(low[i]-high[Z+i])-h*(S/1000);
        if(gap<0)return fail(5,w,v,i,-gap);
    }
    for(int i=0;i<3*Z;++i){
        ZI l=low[i],u=high[i];
        for(int j=i+1;j<=min(3*Z-1,i+8);++j){
            l=min(l,low[j]);u=max(u,high[j]);
        }
        lowerP[2*i+1]=lowerP[2*i]+l;
        lowerP[2*i+2]=lowerP[2*i+1]+l;
        upperP[2*i+1]=upperP[2*i]+u;
        upperP[2*i+2]=upperP[2*i+1]+u;
    }
    const int z=2*Z;
    for(int b=0;b<=z;++b){
        ZI left=lowerP[b]+upperP[z]-upperP[z+b]-b*(S/1000)*h;
        for(int g=b<2*small?2*small:0;g<=z;++g){
            ZI result=left+lowerP[g]+upperP[z+g]-upperP[z+b+g];
            auto P=g<b?lowerP:upperP;
            result+=P[b+g]-P[2*g];
            if(result<0)return fail(6,w,v,b*10000+g,-result);
        }
    }
    return true;
}
int testRange(int w,int v,int h){
    if(centerTest(w,v,h))return 1;
    if(v-w<=1)exit(1);
    int mid=(w+v)/2;
    return testRange(w,mid,h)+testRange(mid,v,h);
}
int main(){
    tables();
    centerTables();
    for(auto row:vector<vector<int>>{{180,200,140},{200,250,190},{250,1600,260}}){
        int n=testRange(row[0]*1000,row[1]*1000,row[2]);
        printf("sector %d..%d h=%d cells=%d\n",row[0],row[1],row[2],n);
        fflush(stdout);
    }
}
