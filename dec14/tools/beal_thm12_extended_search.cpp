// Proves-too-much test of Beal paper Theorem 1.2 beyond the paper's own search range.
// Theorem 1.2 (last clause): if two terms of a primitive sum of 3-full integers are 4-full outside 3,
// then M < 2^57.  First clause with P(T_i T_j) = 1: M < 2^65.
// Case I : x, y in F4*(N) (4-full outside 3), third |x +- y| in F3(N).           Theorem => no hit with M >= 2^57.
// Case II: x in 8*F4o*(N/8), y in F4o*(N) (odd), third odd 3-full.                Theorem => no hit with M >= 2^65.
// A coprime hit with M in [2^57, N) (Case I) or [2^65, N) (Case II) would refute the theorem.
// Written independently of the paper's exact.cpp (same task, own code).  Usage: ./a.out CASE BITS
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <algorithm>
typedef unsigned __int128 U; typedef uint64_t u64;
static void gen(std::vector<U>& out, int lo, int e, U cur, U N, int step){
  if(e<lo){ out.push_back(cur); return; }
  for(U b=1;;b+=step){ U z=cur; bool over=false; for(int k=0;k<e;k++){ if(z > (N-1)/b){over=true;break;} z*=b; }
    if(over) return; gen(out,lo,e-1,z,N,step); }
}
static std::vector<U> full(int r, U N, bool odd, U scale, bool star){
  std::vector<U> v; int step=odd?2:1;
  if(scale<N) gen(v,r,2*r-1,scale,N,step);
  if(star && 27*scale<N) gen(v,r,2*r-1,27*scale,N,step);
  std::sort(v.begin(),v.end()); v.erase(std::unique(v.begin(),v.end()),v.end()); return v; }
struct Set { std::vector<U> t; std::vector<uint8_t> bits; u64 mask; static const int BB=31;
  static u64 h1(U x){ return ((u64)x*0x9E3779B97F4A7C15ULL ^ (u64)(x>>64)*0xC2B2AE3D27D4EB4FULL); }
  Set(const std::vector<U>& v){ u64 n=1; while(n<2*v.size()) n<<=1; t.assign(n,0); mask=n-1; bits.assign((1ULL<<BB)/8,0);
    for(U x: v){ u64 h=h1(x); bits[(h>>(64-BB))>>3] |= 1<<((h>>(64-BB))&7); u64 i=h&mask; while(t[i]) i=(i+1)&mask; t[i]=x; } }
  inline bool has(U x) const { u64 h=h1(x); u64 b=h>>(64-BB); if(!(bits[b>>3]&(1<<(b&7)))) return false;
    for(u64 i=h&mask; t[i]; i=(i+1)&mask) if(t[i]==x) return true; return false; } };
static U g(U a,U b){ while(b){U r=a%b;a=b;b=r;} return a; }
static void pr(U x){ char s[64]; int n=0; if(!x){printf("0");return;} while(x){s[n++]='0'+(int)(x%10); x/=10;} while(n) putchar(s[--n]); }
int main(int argc,char**argv){
  int cs=atoi(argv[1]); int bits=atoi(argv[2]); U N=((U)1)<<bits; U thr = ((U)1)<<(cs==1?57:65);
  std::vector<U> X,Y,T;
  if(cs==1){ X=full(4,N,false,1,true); Y=X; T=full(3,N,false,1,false); }
  else { X=full(4,N/8+1,true,1,true); for(auto&x:X) x*=8; X.erase(std::remove_if(X.begin(),X.end(),[&](U x){return x>=N;}),X.end());
         Y=full(4,N,true,1,true); T=full(3,N,true,1,false); }
  printf("case %d N=2^%d |X|=%zu |Y|=%zu |T|=%zu\n",cs,bits,X.size(),Y.size(),T.size()); fflush(stdout);
  Set S(T);
  for(U z: T) if(!S.has(z)) { printf("FAIL hash self-test\n"); return 2; }
  u64 pairs=0,hs=0,hd=0,cps=0,cpd=0,big=0;
  #pragma omp parallel for schedule(dynamic,64) reduction(+:pairs,hs,hd,cps,cpd,big)
  for(size_t i=0;i<X.size();i++){ U x=X[i];
    for(size_t j=(cs==1?i:0); j<Y.size(); j++){ U y=Y[j]; pairs++;
      U s=x+y; if(s<N && S.has(s)){ hs++; if(g(x,y)==1){ cps++; U M=s; if(M>=thr) big++;
          #pragma omp critical
          { printf("COPRIME SUM x="); pr(x); printf(" y="); pr(y); printf(" M>=thr:%d\n",(int)(M>=thr)); } } }
      U d= y>x? y-x : x-y; if(d && S.has(d)){ hd++; if(g(x,y)==1){ cpd++; U M= x>y?x:y; if(M>=thr) big++;
          #pragma omp critical
          { printf("COPRIME DIFF x="); pr(x); printf(" y="); pr(y); printf(" M>=thr:%d\n",(int)(M>=thr)); } } }
    } }
  printf("pairs=%llu sum hits=%llu (coprime %llu) diff hits=%llu (coprime %llu)\n",(unsigned long long)pairs,(unsigned long long)hs,(unsigned long long)cps,(unsigned long long)hd,(unsigned long long)cpd);
  printf("%s: %llu coprime hits at or above the theorem's threshold\n", big? "REFUTES THEOREM 1.2":"CONSISTENT", (unsigned long long)big);
  return 0; }
