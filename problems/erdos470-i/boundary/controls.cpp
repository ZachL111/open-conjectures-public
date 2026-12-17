// Force true equalities with S(b) treated as an independent parameter.
#define UNIT_TEST
#include "boundary.cpp"
Z power(U p,int a){
    Z x;mpz_ui_pow_ui(x.get_mpz_t(),p,a);return x;
}
int main(){
    L n=0;
    for(U q:{100003,100019,500009,1000033,3511111,77777777,128398861,479748991}){
        for(int a=1;a<=8;++a)for(int b=1;b<=6;++b)for(int e:{6,10,18}){
            for(U f:{1,2,11,50,500}){
                U r=q*f+1087;r|=1;
                Z Q=power(q,a),R=power(r,b);
                Z J=((q*Q-1)/(q-1))*((r*R-1)/(r-1));
                // m and s can be scaled from an exact rational solution.
                Z m=J*(Z(1)<<160),s=2*Q*R*(Z(1)<<160)+e;
                // Here s*J - 2*m*Q*R = e*J. Use the rational parameters
                // m/J and s/J, so the desired excess is exactly e.
                assert(s*J-2*m*Q*R==e*J);
                Z d=2*m-s;assert(d>0);
                Z x=2*m*H/d;
                assert(x>H&&x+1<(Z(1)<<61));
                U y=x.get_ui();
                assert(possible(q,y,y+1));
                assert(possible(q,y-H/200000,y+1+H/200000));
                n+=2;
            }
        }
    }
    cout<<"positive interval checks "<<n<<endl;
}
