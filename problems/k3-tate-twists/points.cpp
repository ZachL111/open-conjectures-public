// Independently count the double plane over F_{5^d}, d=1,...,10.
// c++ -std=c++17 -O3 points.cpp -o points && ./points
// No coefficients of a Frobenius polynomial or expected counts are inputs.
#include <cstdint>
#include <stdexcept>
#include <iostream>
#include <vector>
using I = std::int64_t;
using U = std::uint32_t;
using V = std::vector<U>;
constexpr I mod = 2013265921;
constexpr I fifth = 645581151;

void require(bool b) {
    if (!b) throw std::runtime_error("point-count verification failed");
}
I power(I a,I k){
    I r=1;
    for(;k;k>>=1,a=a*a%mod) if(k&1) r=r*a%mod;
    return r;
}
// Additive Fourier transform on (Z/5)^d, with no floating point operations.
void fourier(V& a, bool inverse) {
    const int size=int(a.size());
    const I w=power(fifth,inverse?4:1);
    const I w2=w*w%mod,w3=w*w2%mod,w4=w*w3%mod;
    for (int step=1;step<size;step*=5)
      for (int block=0;block<size;block+=5*step)
        for (int i=block;i<block+step;++i) {
            I x=a[i],y=a[i+step],z=a[i+2*step],u=a[i+3*step],v=a[i+4*step];
            auto dot = [&](I b,I c,I d,I e) {
                // Intermediate additions use int64_t. Each product < mod^2.
                return U((x+(b*w+c*w2)%mod+(d*w3+e*w4)%mod)%mod);
            };
            a[i]=U((x+y+z+u+v)%mod);
            a[i+step]=dot(y,z,u,v);
            a[i+2*step]=dot(u,y,v,z);
            a[i+3*step]=dot(z,v,y,u);
            a[i+4*step]=dot(v,u,z,y);
        }
    if(inverse) {
        I inv=power(size,mod-2);
        for (U& x:a) x=U(x*inv%mod);
    }
}
// Elements have base-five digits in the polynomial basis 1,t,...,t^(d-1).
// Encoding r means t^d = r(t). Verify that all q-1 units occur in one cycle.
constexpr int reduction[]={0,2,8,7,32,7,8,7,32,37,107};
int add(int x,int y) {
    int scale=1,s=0;
    while(x||y) {
        s+=scale*((x%5+y%5)%5);
        x/=5;y/=5;scale*=5;
    }
    return s;
}
void count(int d) {
    int q=1;
    for(int j=0;j<d;++j) q*=5;
    int mult[5]={};
    for(int j=1;j<5;++j) mult[j]=add(mult[j-1],reduction[d]);
    int a=1;
    std::vector<int> orbit(q-1);
    std::vector<signed char> chi(q);
    for(int j=0;j<q-1;++j) {
        require(a>0 && a<q && chi[a]==0);
        orbit[j]=a; chi[a]=(j%2==0?1:-1);
        a=add((5*a)%q,mult[(5*a)/q]);
    }
    require(a==1);
    // On x=1 the sextic separates as U(y)+V(z).
    V left(q),right(q);
    left[0]=right[0]=1; // argument 0
    I infinity=2; // the character terms for [0:1:0] and [0:0:1]
    for(int j=0;j<q-1;++j) {
        auto t=[&](int k){return orbit[(k*j)%(q-1)];};
        const int r1=t(1),r2=t(2),r3=t(3),r4=t(4),r5=t(5),r6=t(6);
        // Multiplication by -1 adds half of q-1 to the exponent.
        auto neg=[&](int k){return orbit[(k*j+(q-1)/2)%(q-1)];};
        const int z1=add(add(r1,r2),r5);
        const int l=add(add(z1,add(r3,r3)),add(r4,neg(6)));
        const int r=add(add(z1,z1),add(neg(3),neg(6)));
        ++left[l]; ++right[r];
        infinity+=chi[add(1,r6)];
    }
    I naive=0;
    if(d<=4) for(int i=0;i<q;++i) for(int j=0;j<q;++j)
        naive+=I(left[i])*right[j]*chi[add(i,j)];
    fourier(left,false); fourier(right,false);
    for(int i=0;i<q;++i) left[i]=U(I(left[i])*right[i]%mod);
    fourier(left,true);
    // Each convolution coefficient is bounded by 6*q < mod since V has degree six.
    I total=0,affine=0;
    require(6*q<mod);
    for(int i=0;i<q;++i) {
        require(I(left[i])<=6*q);
        affine+=I(left[i])*chi[i];
        total+=left[i];
    }
    require(total==I(q)*q);
    if (d<=4) require(affine==naive);
    I points=I(q)*q+q+1+affine+infinity;
    std::cout<<d<<" "<<q<<" "<<affine<<" "<<infinity<<" "
             <<points<<" "<<points-I(q)*q-1<<std::endl;
}
int main() {
    for(I i=2;i*i<=mod;++i) require(mod%i!=0);
    require(fifth!=1 && power(fifth,5)==1);
    std::cout<<"degree field_size affine_sum infinity_sum points H2_trace\n";
    for(int d=1;d<=10;++d) count(d);
}
