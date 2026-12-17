#include "masks.hpp"
#include<tuple>
#include<unordered_map>
using namespace std;
struct H { size_t operator()(Bits a)const{return uint64_t(a)*257+uint64_t(a>>64)*262147;} };
uint16_t colmap[512][18];
// Minimum over the two independent dihedral actions, including reflections.
Bits canon(Bits a){
 Bits z=ALL;
 for(int k=0;k<18;k++){
 Bits b=0,c=0;
 for(int i=0; i<9;i++){
  Bits t=colmap[(a>>(9*i))&511][k];
  b=(b<<9)|t;c|=t<<(9*i);
 }
 for(int i=0;i<9;i++){
  z=min(z,min(b,c));
  b=((b<<9)&ALL)|(b>>72);
  c=((c<<9)&ALL)|(c>>72);
 }
 }
 return z;
}
Bits trans(Bits a){
 Bits b=0;while(a){int k=first(a);a&=a-1;b|=cell(k%9,k/9);}return b;
}

bool collecting=true;
set<Bits> candidates; 
map<Bits,int> labels;
unordered_map<Bits,int,H> mem;
int encode(Bits a){
 auto it=mem.find(a); if(it!=mem.end())return it->second;
 Bits u=canon(a);
 if(collecting){candidates.insert(u);return mem[a]=0;}
 auto q=labels.find(u);return mem[a]=(q==labels.end()?0:q->second);
}
using Row=array<int,10>;
using Poly=array<Row,3>;
set<Poly> F;
set<pair<int,int>> joins;
struct Record { Bits b;int8_t score;int8_t w; }; 
Record cache[1<<21];
// Normalize by the expected sign in this slot. Cache entries check full keys.
void emit(){
 int n=0; for(Bits a:T)n+=size_of(a);
 auto p=project(T);int s=0,h[27];
 for(int i=0;i<27;i++){
  
 unsigned long k=(uint64_t(p[i])*0xA790cb7aa951b257ULL+uint64_t(p[i]>>64)*0x942872a20a07739dULL)>>(64-21);
 Record& R=cache[k];if(R.b!=p[i]){
  int a[2]={};
  for(auto x:pairs2){int t=type2(x.slope);a[t]=max(a[t],size_of(x.points&p[i]));}
  R.b=p[i]; R.w=table.count(p[i])?table[p[i]]:100*((a[0]>a[1])-(a[0]<a[1]));
  R.score=2*max(a[0],a[1])-size_of(p[i]);
 }
 s+=(i/9==1?-1:1)*R.w;
 h[i]=R.score;
 }
 assert(abs(s)>=2050);
 Poly p3{}; int any=0;for(int i=0;i<3;i++){
 Row r={};r[0]=n;
 for(int j=0;j<9;j++)if(h[9*i+j]<=10){
  Bits b=p[9*i+j];if((i==1)^(s<0))b=trans(b);
  int k=encode(b);
  if(k){r[1+j]=k;any++;}
 }
 sort(r.begin()+1,r.end());p3[i]=r;
 }
 if(any){
  // Two retained labels from different rows, while the third row
  // has at least one mask of margin at least eight.
  for(int i=0;i<3;i++){
   if(*max_element(h+9*i,h+9*i+9)<8)continue;
   for(int a=1;a<=9;a++)for(int b=1;b<=9;b++){
    int j=p3[(i+1)%3][a],k=p3[(i+2)%3][b];
    if(j&&k)joins.emplace(min(j,k),max(j,k));
   }
  }
  sort(p3.begin(),p3.end());F.insert(p3);
 }
}
int main(int argc,char**argv){
 init();weights();for(int k=0;k<18;k++)for(int a=0;a<512;a++)for(int j=0;j<9;j++)if(a>>j&1)colmap[a][k]|=1<<((9+k%9+(k<9?j:-j))%9);



 // On pass one collect labels, on pass two record triples of rows.
 for(int pass=0;pass<2;pass++){
  collecting=pass==0;
  mem.clear();
  for(int f=1;f<argc;f++){
   FILE*g=fopen(argv[f],"rb");assert(g);
   while(true){
    size_t bytes=fread(T.data(),1,sizeof(T),g);
    if(!bytes){assert(feof(g));break;}
    assert(bytes==sizeof(T));emit();
   }
   fclose(g);
  }
  if(collecting){
   // Labels are ordered numerically by their canonical 81-bit masks.
   for(Bits b:candidates)if(candidates.count(canon(trans(b))))
    labels.emplace(b,1+labels.size());
  }
 }
 ofstream out("reduced.txt");
 out<<labels.size()<<'\n';
 for(auto [b,k]:labels){
  out<<k<<" "<<labels.at(canon(trans(b)));
  for(int j=0;j<9;j++)out<<" "<<int((b>>(9*j))&511);
  out<<'\n';
 }
 for(auto t:F){
  out<<t[0][0];
  for(auto r:t)for(int i=1;i<=9;i++)out<<" "<<r[i];
  out<<'\n';
 }
 out.close();assert(out);
 ofstream pairs("joins.txt");
 for(auto [a,b]:joins)pairs<<a<<" "<<b<<'\n';
 pairs.close();assert(pairs);
}
