// Arithmetic controls with constructed equalities. No primality required.
#define CONTROLS
#include "pairs.cpp"
int main(){
    assert(fegetround()==FE_TONEAREST);
    L examples=0;
    for(L offset:{-1,5,7,11,15})for(L bits=10;bits<=38;bits++)
    for(L a=0;a<8;a++)for(L shift:{0,1,4,8,16,24,32}){
        e=offset;
        L q=(1L<<bits)+101+18*a;
        Z r=(Z(q)<<shift)+231;
        Z mod=2*Z(q)*q*r*r, J=(Z(q)*q+q+1)*(r*r+r+1);
        Z inv;
        if(!mpz_invert(inv.get_mpz_t(),J.get_mpz_t(),mod.get_mpz_t()))continue;
        Z s=(e*inv)%mod+mod,m=(s*J-e)/mod,d=2*m-s;
        assert(d>0 && m*mod+e==s*J);
        Z M=Z(1)<<48,al=2*m*M/d,be=al+1;
        D A=ldexp(al.get_d(),-48),B=nextafter(ldexp(be.get_d(),-48),INFINITY);
        Job j{{m,s,s,m,1,{},3},q-14,q+14,A,B,scaled(al>>7),scaled((be>>7)+1)};
        double v[8];
        for(L i=0;i<8;i++)v[i]=q+2*(i-a);
        assert((q+14)*d<4*m);
        seen=false;target=q;
        scan(j,v,v+8);
        assert(seen);
        ++examples;
    }
    cout<<"Exact synthetic equalities "<<examples<<" retained"<<endl;
}
