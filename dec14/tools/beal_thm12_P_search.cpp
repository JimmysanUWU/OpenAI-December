// Proves-too-much test of the SECOND bound of Beal paper Theorem 1.2 (thm:orders),
//     M < 2^42 * P(T1 T2 T3)^(17550000/4362877)   for every primitive sum of 3-full integers,
// where P(T) is the product of the primes p >= 5 with v_p(T) = 3, in the range where it is not trivial.
// With P = 1 the bound is M < 2^42; with P = p it is M < 2^42 p^4.0225, below 2^62 for p <= 31.
// The paper's own searches only cover P = 1 configurations up to the thresholds.
//
// F = 3-full integers in which every prime >= 5 has order >= 4 (2 and 3 may have order 3).
// G_p = p^3 * (elements of F prime to p).
// Search A: x <= y in F, z = x + y or y - x in F (P = 1) or in G_p, p = 5..31 (P = p).
// Search B: x in G_p (p = 5, 7), y in F, z = x + y or |x - y| in F (P = p).
// Every coprime hit is printed with log2 M and log2 of the bound; one at or above the bound refutes it.
// Usage: ./a.out BITS_A BITS_B
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cmath>
#include <vector>
#include <algorithm>
typedef unsigned __int128 U; typedef uint64_t u64;
static void gen(std::vector<U>& out, int lo, int e, U cur, U N, int step){
  if(e<lo){ out.push_back(cur); return; }
  for(U b=1;;b+=step){ U z=cur; bool over=false; for(int k=0;k<e;k++){ if(z > (N-1)/b){over=true;break;} z*=b; }
    if(over) return; gen(out,lo,e-1,z,N,step); }
}
static bool CONTROL=false;  // CONTROL=1: F = all 3-full numbers (positive control: known sums must appear)
static std::vector<U> Fset(U N){
  if(CONTROL){ std::vector<U> f; gen(f,3,5,1,N,1); std::sort(f.begin(),f.end()); f.erase(std::unique(f.begin(),f.end()),f.end()); return f; }
  std::vector<U> m; gen(m,4,7,1,N,2);              // odd 4-full (representation b4^4 b5^5 b6^6 b7^7)
  std::vector<U> f;
  for(U x: m){ if(x%3==0) continue;
    for(U a2=1; a2<=(N-1)/x; a2 = (a2==1? 8 : a2*2)){
      for(U a3=1; a2*a3 <= (N-1)/x; a3 = (a3==1? 27 : a3*3)) f.push_back(x*a2*a3); } }
  std::sort(f.begin(),f.end()); f.erase(std::unique(f.begin(),f.end()),f.end()); return f; }
struct Set { std::vector<U> t; u64 mask;
  static u64 h1(U x){ u64 z=(u64)x ^ ((u64)(x>>64)*0xC2B2AE3D27D4EB4FULL); z+=0x9E3779B97F4A7C15ULL;  // splitmix64 finalizer: F has many
    z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31); }  // values with long runs of trailing zeros
  Set(const std::vector<U>& v){ u64 n=1; while(n<2*v.size()+2) n<<=1; t.assign(n,0); mask=n-1;
    for(U x: v){ u64 i=h1(x)&mask; while(t[i]) i=(i+1)&mask; t[i]=x; } }
  inline bool has(U x) const { for(u64 i=h1(x)&mask; t[i]; i=(i+1)&mask) if(t[i]==x) return true; return false; } };
static U g(U a,U b){ while(b){U r=a%b;a=b;b=r;} return a; }
static double lg(U x){ return log2((double)x); }
static const int PR[] = {5,7,11,13,17,19,23,29,31};
static const double EXPO = 17550000.0/4362877.0;
static u64 violations = 0, coprime_hits = 0;
static void report(const char* tag, U a, U b, U c, int P){
  // a + b = c (all positive), pairwise coprime
  U M = c; double bound = 42.0 + EXPO*log2((double)P);
  bool viol = lg(M) >= bound;
  #pragma omp critical
  { coprime_hits++; if(viol) violations++;
    printf("%s P=%d  %.0f + %.0f = %.0f  log2M=%.3f  log2bound=%.3f %s\n", tag, P, (double)a, (double)b, (double)c, lg(M), bound, viol?"VIOLATION":"ok"); }
}
int main(int argc,char**argv){
  int bA=atoi(argv[1]), bB=atoi(argv[2]); CONTROL = getenv("CONTROL") && atoi(getenv("CONTROL"));
  U NA=((U)1)<<bA, NB=((U)1)<<bB;
  std::vector<U> F=Fset(NA);
  std::vector<U> G; for(int p: PR){ U p3=(U)p*p*p; for(U f: F){ if(f>(NA-1)/p3) break; if(f%p) G.push_back(p3*f); } }
  printf("N_A=2^%d |F|=%zu |G(5..31)|=%zu   N_B=2^%d\n",bA,F.size(),G.size(),bB); fflush(stdout);
  Set SF(F), SG(G);
  for(U z: F) if(!SF.has(z)){ printf("FAIL hash\n"); return 2; }
  auto Pof=[&](U z)->int{ for(int p: PR){ U p3=(U)p*p*p; if(z%p3==0 && (z/p3)%p!=0 && SF.has(z/p3)) return p; } return 0; };
  u64 pairs=0;
  // Search A
  #pragma omp parallel for schedule(dynamic,64) reduction(+:pairs)
  for(size_t i=0;i<F.size();i++){ U x=F[i];
    for(size_t j=i;j<F.size();j++){ U y=F[j]; pairs++;
      U s=x+y;
      if(s<NA){ if(SF.has(s)){ if(g(x,y)==1) report("A-sum",x,y,s,1); }
                else if(SG.has(s)){ int p=Pof(s); if(p && g(x,y)==1) report("A-sum",x,y,s,p); } }
      U d=y-x; if(d){ if(SF.has(d)){ if(g(x,y)==1) report("A-diff",x,d,y,1); }
                      else if(SG.has(d)){ int p=Pof(d); if(p && g(x,y)==1) report("A-diff",x,d,y,p); } } } }
  printf("search A pairs=%llu\n",(unsigned long long)pairs); fflush(stdout);
  // Search B
  std::vector<U> FB; for(U f: F) if(f<NB) FB.push_back(f);
  for(int p: {5,7}){ U p3=(U)p*p*p; std::vector<U> Gp; for(U f: FB){ if(f>(NB-1)/p3) break; if(f%p) Gp.push_back(p3*f); }
    u64 pb=0;
    #pragma omp parallel for schedule(dynamic,64) reduction(+:pb)
    for(size_t i=0;i<Gp.size();i++){ U x=Gp[i];
      for(size_t j=0;j<FB.size();j++){ U y=FB[j]; pb++;
        U s=x+y; if(s<NB && SF.has(s) && g(x,y)==1) report("B-sum",x,y,s,p);
        if(x>y){ U d=x-y; if(SF.has(d) && g(x,y)==1) report("B-diff",y,d,x,p); }
        else if(y>x){ U d=y-x; if(SF.has(d) && g(x,y)==1) report("B-diff",x,d,y,p); } } }
    printf("search B p=%d |G_p|=%zu |F|=%zu pairs=%llu\n",p,Gp.size(),FB.size(),(unsigned long long)pb); fflush(stdout); }
  printf("coprime hits=%llu  violations=%llu\n",(unsigned long long)coprime_hits,(unsigned long long)violations);
  printf("%s\n", violations? "REFUTES THE SECOND BOUND OF THEOREM 1.2" : "CONSISTENT");
  return 0; }
