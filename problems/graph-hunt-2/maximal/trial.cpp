#include <cmath>
#include <algorithm>
#include <cstdio>
#include <vector>
using namespace std;
using matrix = vector<vector<double>>;
matrix times(matrix const &a,matrix const &b) {
    int n=a.size();matrix out(n,vector<double>(n));
    for(int i=0;i<n;i++)for(int k=0;k<n;k++)if(a[i][k]>1e-30){
        for(int j=0;j<n;j++) out[i][j]+=a[i][k]*b[k][j];
    }
    for(auto &v:out){
        double s=0;for(double x:v)s+=x;
        for(double &x:v)x/=s;
    }
    return out;
}
void tryit(double b,double alpha) {
    int n=ceil(32/log(b))+5;
    vector<double> m(n),res(n-1);
    for(int i=0;i<n;i++) m[i]=pow(b,i);
    for(int i=0;i+1<n;i++) res[i]=pow(b,alpha*i);
    matrix P(n,vector<double>(n));
    for(int i=0;i+1<n;i++) {
        P[i][i+1]=1e-5/(m[i]*res[i]);P[i+1][i]=1e-5/(m[i+1]*res[i]);
    }
    for(int i=0;i<n;i++){
        P[i][i]=1;for(int j=0;j<n;j++)if(i!=j)P[i][i]-=P[i][j];
    }
    vector<double> best(n);double step=1e-5;
    for(int s=0;s<240 && log(step)<(1+alpha)*log(b)*(n*0.6+1);s++) {
        vector<double> f=P[0];
        for(int k=16;k<32;k++) {
            if(k>=16)for(int i=0;i<n;i++) best[i]=max(best[i],f[i]);
            vector<double> h(n);
            for(int i=0;i<n;i++)for(int j=0;j<n;j++)h[j]+=f[i]*P[i][j];
            f=h;
        }
        P=times(P,P);step*=2;
    }
    printf("b %.6g alpha %.6g n %d max per log %.10g\n",b,alpha,n,2*best[n/2]/log(b));
}
int main(){
  for(double b:{1.18,1.25,1.5,1.75,2.,2.5,3.,4.,5.,6.,8.,10.,12.})
    for(double alpha:{0.8,1.,1.2})tryit(b,alpha);
}
