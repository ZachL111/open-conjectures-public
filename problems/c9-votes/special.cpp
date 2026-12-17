#include <immintrin.h>
#include "masks.hpp"
set<Bits> all17;
void fillrows(Bits a,int i,int head,int prev,int n){
 if(i==9){if(n==17&&!(head&prev)&&stable(head|prev))all17.insert(a);return;}
 for(int b=0;b<512;b++)if(!(b&prev)&&stable(b|prev)){
 int k=size_of(b),t=n+k,rem=8-i;
 if(t+4*(rem/2)+(rem%2?4-max(k,size_of(head)):0)<17)continue;
 fillrows(a|(Bits(b)<<(9*i)),i+1,i?head:b,b,t);}
}
vector<Bits> orbit(Bits a){
 set<Bits> r;
 for(int s:{1,-1})for(int t:{1,-1})for(int x=0;x<9;x++)for(int y=0;y<9;y++){
   Bits v=0;for(Bits b=a;b;b&=b-1){int k=first(b),i=k/9,j=k%9;v|=cell(x+s*i,y+t*j);}r.insert(v);}
 return vector<Bits>(r.begin(),r.end());
}
vector<Bits> base;

// Prefix table. Type bits 1 and 2 mean extendible to a 17- or 18-set.
// Linear probing checks the whole 81-bit key.
constexpr int M=22;
Bits h[1<<M]; unsigned char valid[1<<M];
unsigned idx(Bits a){
 int t=(uint64_t(a)*0xA790cb7aa951b257ULL+uint64_t(a>>64)*0x942872a20a07739dULL)>>(64-M);
 while(h[t] && h[t]!=a)t=(t+1)&((1<<M)-1);
 return t;
}
// Bit 4 marks an allowed exceptional 16-set prefix. Bit 8
// marks a 17-set prefix attaining the triple-of-empty-layers bound.
void make16(int c,Bits a,int t){
 if(c==4){for(int j=1;j<=9;j++){Bits p=a&((ONE<<(9*j))-1);if(p){int k=idx(p);h[k]=p;valid[k]|=4;}}return;}
 for(int i=0;i<9;i++){
  Bits b=0;for(int j=0;j<4;j++)b|=cell(i+2*j,t+2*c);
  make16(c+1,a|b,t);
 }
}
bool saturated(Bits a){
 int hits=0;
 for(int j=0;j<9;j++)for(int i=0;i<9;i++){
  Bits f=col[j]|col[(j+1)%9],g=row[i]|row[(i+1)%9]|row[(i+2)%9];
  hits+=!(a&f&g);
 }
 return hits==4;
}
Bits pref[9][18];
int ok[9][18];
Bits future[1<<M];
Bits allowed[9];
int defect;
// Positions defect and defect+1 both have eight points.
int target(int i){return 8+((i+8-defect)%9)%2;}
bool check(Bits a,int i){
 if(i>=2 && !(valid[idx(a|T[i-1])]&8))return false;
 int has16=0,fails0=0, fails1=0, full=0; Bits potential[9];
 // Extend each known transverse strip, using the transpose for z.
 Bits tr=0;
 for(int j=0;j<9;j++){
  unsigned mask=_pext_u64(a,col[j])|(_pext_u64(a>>63,col[j]>>63)<<7);
  tr|=Bits(mask)<<(9*j);
  unsigned raw=((a>>(9*j))|(a>>(9*((j+1)%9))))&511;
  Bits p=pref[i][j]=(i?pref[i-1][j]:0)|(Bits(raw)<<(9*i));
  int h=idx(p);
  potential[j]=future[h];
  if(p&&!(valid[h]&12))return false;
  has16+=!p||(valid[h]&4)!=0;
  if((!i||ok[i-1][j]) && (valid[h]&1))ok[i][j]=1;
  else{ok[i][j]=0;if(++fails0>=2)return false;}
 }
 if(!has16)return false;
 for(int j=0;j<9;j++){
  unsigned raw=((tr>>(9*j))|(tr>>(9*((j+1)%9))))&511;
  Bits p=pref[i][9+j]=(i?pref[i-1][j+9]:0)|(Bits(raw)<<(9*i));
  int possible=i?ok[i-1][9+j]:3;
  int tag=ok[i][9+j]=possible?possible&valid[idx(p)]:0;
  if(!(tag&1))fails1++;
  if(tag&2)full++;
 }
 if(!full&&fails1>=2)return false;
 // A point of a future layer has to lie in at least one viable
 // 17-strip, or in both when the unique exception is elsewhere.
 if(i>0 && i<8){
  int end=i>=3?8:i+1;
  for(int z=i+1;z<=end;z++){
   Bits free=0;
   for(int j=0;j<9;j++){
    Bits a=potential[j], b=potential[(j+8)%9];
    Bits mask=fails0 ? (a?a:ALL)&(b?b:ALL) : a|b;
    free|=((mask>>(9*z))&511)<<(9*j);
   }
   if(z==i+1)free&=~neighborhood(a);
   if(z==8)free&=~neighborhood(T[0]);
   if(capacity(free)<target(z))return false;
   if(z==i+1)allowed[z]=free;
  }
 }
 T[i]=a;
 if(i==8)audit();
 return true;
}
void extend(int i,Bits a,Bits free,int need){
 if(!need){
 if(check(a,i)&&i<8){
  Bits rest=allowed[i+1];
  if(i==7)rest&=~neighborhood(T[0]);
  extend(i+1,0,rest,target(i+1));
 }
 return;
 }
 if(!free)return;
 if(capacity(free)<need)return;
 for(Bits b=free;b;b&=b-1){
  int q=first(b);extend(i,a|(ONE<<q),b&~closed[q],need-1);
 }
}
int main(int argc,char** argv){
 assert(argc==1 || (argc==3 && atoi(argv[1])>0 && atoi(argv[2])>=0 && atoi(argv[2])<atoi(argv[1])));

 weights();init();fillrows(0,0,0,0,0);
 for(int i=1;i<=9;i++){
  Bits m=(ONE<<(9*i))-1;
  for(Bits a:all17){Bits p=a&m;assert(p);int j=idx(p);h[j]=p;valid[j]|=1;future[j]|=a;}
  for(auto a:pairs2){Bits p=a.points&m;int j=idx(p);h[j]=p;valid[j]|=2;}
 }
 for(Bits a:all17)if(saturated(a))for(int j=1;j<=9;j++){
   Bits p=a&((ONE<<(9*j))-1);valid[idx(p)]|=8;
 }
 for(int j=0;j<9;j++)make16(0,0,j);
 assert(all17.size()==129438);
 while(!all17.empty()){
 Bits x=*all17.begin();
 base.push_back(x);for(Bits y:orbit(x))all17.erase(y);}
 assert(base.size()==423);
 int k=-1;
 defect=8;for(Bits a:base)if(saturated(a)){
 k++;
 if(argc>1&&k%atoi(argv[1])!=atoi(argv[2]))continue;
 for(Bits b=a;b;b=a&(b-1))if(size_of(b)==target(0) && check(b,0) && check(b^a,1))extend(2,0,allowed[2],target(2));
 }
 summary();
}
