#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <tuple>
#include <vector>
using namespace std;
using mask=uint32_t;
int n,q,P[4][33];
vector<mask> balanced;
void visit(int i,int r,mask x, array<int,4> req){
    if(n-i<r)return;
    for(int k=1;k<=q;k++) if(req[k]<P[k][i+r]-P[k][i] || req[k]>P[k][n]-P[k][n-r])return;
    if(r==0){balanced.push_back(x);return;}
    visit(i+1,r,x,req);
    for(int k=1;k<=q;k++) req[k]-=P[k][i+1]-P[k][i];
    visit(i+1,r-1,x|(mask(1)<<(n-1-i)),req);
}
int toggles(mask s){
    auto wrap=(s<<(33-n-1))>>31;
    return popcount((s&(~mask(0)>>(32-n)))^(((s<<1)|wrap)&(~mask(0)>>(32-n))));
}
string signs(mask x){
    string out;
    for(int i=n-1;i>=0;i--) out+=((x>>i)&1)?'+':'-';
    return out;
}
int main(){
    for(int i=0;i<32;i++) for(int k=1,a=1;k<4;k++) P[k][i+1]=P[k][i]+(a*=i);
    for(q=2;q<=3;q++)for(n=4;n<=(q==2?24:32);n+=4){
        array<int,4> req{};bool possible=true;
        for(int k=1;k<=q;k++){req[k]=P[k][n]/2;possible&=(P[k][n]%2==0);}
        balanced.clear();
        if(possible)visit(0,n/2,0,req);
        int count=0;tuple<int,int,mask,mask> best{1000,0,0,0};
        for(auto s:balanced)for(auto sd:balanced){
            if(popcount(s&sd)!=n/4)continue;
            count++;
            mask d=~(s^sd)&(~mask(0)>>(32-n));
            best=min(best,tuple{abs(n-2*toggles(s)),toggles(s)+toggles(d),s,d});
        }
        cout<<"degree="<<q<<" n="<<n<<" balanced="<<balanced.size()<<" pairs="<<count;
        if(count){
            auto [lag,total,s,d]=best;
            cout<<" abs lag="<<lag<<" transitions="<<total<<" s="<<signs(s)<<" d="<<signs(d)<<endl;
            break;
        }
        cout<<endl;
    }
}
