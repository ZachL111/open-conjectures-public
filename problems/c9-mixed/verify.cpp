#include <algorithm>
#include <array>
#include <vector>
#include <cstdio>
#include <cstdint>
#include <cassert>
#include <cstdlib>
using namespace std;
using Row = array<int,9>;
vector<Row> R; vector<int> cnt;
vector<vector<int>> nxt;
long long nodes[12],leaves,tests;
int rows[9],target=37;
int low[10][9],inc[10][9];
int t;
// A domain is a bitset of possible labels. Rotate by +1 and -1.
int nb(int x){return ((x*2+(x>>(t-1)))|(x/2+((x%2)<<(t-1))))&((1<<t)-1);}
int pt[9][9],mask[81],n;
int adj[81][12],deg[81];
bool propagate(int color[]){
  bool change=true;
  while(change){
    change=false;
    for(int i=0;i<n;i++){
      int s=nb(color[i]);
      for(int k=0;k<deg[i];k++){
        int j=adj[i][k];
        int a=color[j]&s;
        if(!a)return false;
        if(a!=color[j]){color[j]=a;change=true;}
      }
    }
  }
  return true;
}
bool solve(int C[]){
  if(!propagate(C))return false;
  int u=-1,t=10;
  for(int i=0;i<n;i++){
    int r=__builtin_popcount(C[i]);
    if(r>=2 && r<t){t=r;u=i;}
  }
  if(u==-1)return true;
  for(int x=C[u];x;x&=x-1){
    int A[81];copy(C,C+n,A);A[u]=x&-x;
    if(solve(A))return true;
  }
  return false;
}
bool good(int h,bool complete){
  n=0;
  for(int i=0;i<h;i++)for(int j=0;j<9;j++){
    int r=R[rows[i]][j];pt[i][j]=-1;
    while(r--){
      pt[i][j]=n;mask[n]=t==9 && i<2 ? 1<<j : t==9 && j<2 ? 1<<i :
        i<2 && j<2 ? 1<<j : (1<<t)-1;
      if(i<2&&j<2)assert(i==j);
      deg[n]=0;n++;
    }
  }
  for(int i=0;i<h;i++)for(int j=0;j<9;j++){
    int a=pt[i][j];
    if(a<0)continue;
    // A double cell has no occupied neighboring cell.
    if(R[rows[i]][j]==2){
      adj[a][deg[a]++]=a-1;adj[a-1][deg[a-1]++]=a;
    }
    for(int k=-1;k<=1;k++)for(int l=-1;l<=1;l++){
      if(!k&&!l)continue;
      int v=(i+k+9)%9;if(v>=h)continue;
      int b=pt[v][(j+l+9)%9];if(b>=0)adj[a][deg[a]++]=b;
    }
  }
  if(!complete)return propagate(mask);
  tests++;return solve(mask);
}
// The first h rows are present, m tokens used, rem strip deficit left.
void rec(int h,int m,int rem){
  nodes[h]++;
  int e=h==8?(9-cnt[rows[0]]):9;
  for(int z:nxt[rows[h-1]]){
    int d=9-cnt[rows[h-1]]-cnt[z];if(d>rem)break;
    int u=cnt[z];
    if(h==8 && (u>e||m+u!=target))continue;
    if(h==7 && m+9<target)continue;
    int hleft=8-h;
    if(m+u+9*(hleft/2)+(hleft%2?min(9-u,9-cnt[rows[0]]):0)<target)continue;
    rows[h]=z;
    // Complementary bound obtained by completing column pairs separately.
    int ub=0;
    for(int j=0;j<9;j++){
       int l=(j+1)%9;
       int a=R[z][j]+R[z][l];
       int b=R[rows[0]][j]+R[rows[0]][l];
       inc[h][j]=inc[h-1][j]+a;
       low[h][j]=max(low[h-1][j],int(a!=1));
       int upper=inc[h][j]+(hleft%2?hleft+1-max(a,b):hleft-max(0,a+b-2));
       ub+=min(9-low[h][j],upper);
    }
    if(ub<target*2)continue;
    if(h==8){
      if(!binary_search(nxt[z].begin(),nxt[z].end(),rows[0]))continue;
      leaves++;
      if(good(9,true)){
        puts("counterexample");exit(1);
      }
    }else {
      if(h>=3 && !good(h+1,false))continue;
      rec(h+1,m+u,rem-d);
    }
  }
}
int main(int argc,char**argv){
  if(argc!=2)return 2;
  t=atoi(argv[1]);
  if(t!=7 && t!=9)return 2;
  target=(t==9 ? 37 : 39);
  // Descending weight, so a deficit cut permits a break.
  for(int c=9;c>=0;c--)for(int x=0;x<19683;x++){
    int b=x,t=0;Row a{};bool ok=true;
    for(int i=0;i<9;i++){a[i]=b%3;t+=b%3;b/=3;}
    if(t!=c || a[0]+a[1]!=1)continue;
    for(int i=0;i<9;i++)if(a[i]+a[(i+1)%9]>2)ok=false;
    if(ok){R.push_back(a);cnt.push_back(c);}
  }
  nxt.resize(R.size());
  for(int i=0;i<int(R.size());i++)for(int j=0;j<int(R.size());j++){
    bool ok=true;
    for(int k=0;k<9;k++){
      int l=(k+1)%9;
      if(R[i][k]+R[i][l]+R[j][k]+R[j][l]>2){ok=false;break;}
    }
    if(ok)nxt[i].push_back(j);
  }
  printf("cycle %d, rows %d\n",t,(int)R.size());
  for(int i=0;i<int(R.size());i++)if(R[i][0]==1)for(int j:nxt[i]){
    if(cnt[i]+cnt[j]!=9)break;
    rows[0]=i;rows[1]=j;
    for(int l=0;l<9;l++){
      inc[1][l]=2;low[1][l]=(R[i][l]+R[i][(l+1)%9]!=1);
    }
    rec(2,9,81-2*target);
  }
  for(int h=2;h<=8;h++)printf("height %d: %lld\n",h,nodes[h]);
  printf("n=%d, candidates %lld, tested %lld\n",target,leaves,tests);
}
