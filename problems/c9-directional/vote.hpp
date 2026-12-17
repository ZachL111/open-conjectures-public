#include <map>
#include <fstream>
// Scores are in hundredths of a vote. All inequalities are exact.
map<Bits,int> table;
void weights(){
 ifstream input("table.txt");
 for(int t=0;t<55;t++){
   Bits a=0;
   for(int i=0;i<9;i++){int r;input>>r;assert(input&&0<=r&&r<512);a|=Bits(r)<<(9*i);}
   int vote;input>>vote;assert(input&&abs(vote)<=100);
   for(int u:{1,-1})for(int v:{1,-1})
   for(int x=0;x<9;x++)for(int y=0;y<9;y++)for(int flip:{0,1}){
      Bits mask=0;
      for(Bits b=a;b;b&=b-1){
        int i=first(b)/9,j=first(b)%9;if(flip)swap(i,j);
        mask|=cell(x+u*i,y+v*j);
      }
      int val=flip?-vote:vote;
      auto answer=table.emplace(mask,val); assert(answer.first->second==val);
   }
 }
}
int lowScore[6]={2700,2700,2700,2700,2700,2700};
int maxOpp[6],minRight[6]={18,18,18,18,18,18},peak[6];
uint64_t leaves[6];
void audit(){
 int n=0;for(int i=0;i<9;i++){
   n+=size_of(T[i]);
   assert(!(neighborhood(T[i])&T[(i+1)%9]));
   for(Bits a=T[i];a;a&=a-1)assert(size_of(closed[first(a)]&T[i])==1);
 }
 assert(76<=n&&n<=81);
 auto p=project(T);
 int s=0, margins[27][2];
 for(int i=0;i<27;i++){
   // Slope 4 has type 0. A positive vote favors type 0.
   int hits[2]={};
   for(auto b:pairs2){
     int c=type2(b.slope);
     hits[c]=max(hits[c],size_of(p[i]&b.points));
   }
   auto q=table.find(p[i]);
   int w=q==table.end()?100*((hits[0]>hits[1])-(hits[0]<hits[1])):q->second;
   s+=(i/9==1?-1:1)*w;
   for(int j=0;j<2;j++)margins[i][j]=2*hits[j^(i/9==1)]-size_of(p[i]);
 }
 // Compare each expected margin to the best margin of the opposite type.
 int d=81-n,r=18,l=-18,k=0;
 for(int j=0;j<27;j++){
   r=min(r,margins[j][s<0]);l=max(l,margins[j][s>=0]);
   k+=margins[j][s>=0]>=8;
 }
 ++leaves[d];
 static FILE* stream=fopen("weak.bin","wb"); assert(stream);
 bool weak=false;
 for(int j=0;j<27;j++)weak|=margins[j][s<0]<=10;
 if(weak)assert(fwrite(T.data(),sizeof(Bits),9,stream)==9);
 assert(abs(s)>=(n==76?2050:n==77?2500:2700));
 assert(n<78 || r>=(n==78?8:12));
 assert(l<=10 && k<=1);
 lowScore[d]=min(lowScore[d],abs(s));
 maxOpp[d]=max(maxOpp[d],l);
 minRight[d]=min(minRight[d],r);
 peak[d]=max(peak[d],k);
}
void summary(){
 for(int d=0;d<6;d++) if(leaves[d])
   cout<<81-d<<" "<<leaves[d]<<" "<<lowScore[d]<<" "<<minRight[d]
       <<" "<<maxOpp[d]<<" "<<peak[d]<<endl;
}
