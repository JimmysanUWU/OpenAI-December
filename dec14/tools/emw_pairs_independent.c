/* Independent enumeration of powerful numbers up to X (n = r^2 s^3, s squarefree), sorted.
   Reports: (1) any powerful triple n-d, n, n+d with d in {1,2} (EMW Theorem 1.1 says none);
   (2) all pairs (n, n+1) with 4 | n, and all pairs (n, n+2) with n odd, n > d, for comparison with
   the paper's step-one and step-two tables (complete there because n s^3 <= n^2 << 2^114).
   Usage: ./a.out X  (X <= 1e18). Output pairs on stdout lines "P1 n" and "P2 n". */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef unsigned long long u64;
static int cmp(const void*a,const void*b){u64 x=*(const u64*)a,y=*(const u64*)b;return x<y?-1:x>y;}
int main(int argc,char**argv){
  u64 X=strtoull(argv[1],0,10);
  u64 smax=(u64)cbrtl((long double)X)+2;
  char *sqf=malloc(smax+1); for(u64 i=0;i<=smax;i++) sqf[i]=1;
  for(u64 p=2;p*p<=smax;p++) for(u64 q=p*p;q<=smax;q+=p*p) sqf[q]=0;
  size_t cap=(size_t)(2.2*sqrtl((long double)X))+1000000, n=0; u64*v=malloc(cap*8);
  for(u64 s=1;s<=smax;s++){ if(!sqf[s]) continue; unsigned __int128 s3=(unsigned __int128)s*s*s; if(s3>X) break;
    for(u64 r=1;;r++){ unsigned __int128 val=(unsigned __int128)r*r*s3; if(val>X) break; if(n>=cap){fprintf(stderr,"cap\n");return 1;} v[n++]=(u64)val; } }
  qsort(v,n,8,cmp);
  size_t dup=0; for(size_t i=1;i<n;i++) if(v[i]==v[i-1]) dup++;
  fprintf(stderr,"X=%llu powerful=%zu duplicates=%zu (must be 0) predicted~%.0f\n",X,n,dup,2.1732543*sqrtl((long double)X));
  u64 trip=0,p1=0,p2=0;
  for(size_t i=0;i+1<n;i++){
    u64 a=v[i];
    if(v[i+1]==a+1){ if(a%4==0){ printf("P1 %llu\n",a); p1++; }  /* pair a, a+1 with 4|a */
       if(i>0 && v[i-1]==a-1){ printf("TRIPLE1 %llu\n",a); trip++; } }
    /* n, n+2 with n odd: find a+2 */
    size_t j=i+1; while(j<n && v[j]<a+2) j++;
    if(j<n && v[j]==a+2 && (a&1) && a>2){ printf("P2 %llu\n",a); p2++;
       /* triple a-2, a, a+2 ? */
       size_t k=i; while(k>0 && v[k]>a-2) k--; if(a>=2 && v[k]==a-2){ printf("TRIPLE2 %llu\n",a); trip++; } }
    /* also pairs n-1? handled via a as center */
  }
  fprintf(stderr,"pairs(4|n, n+1)=%llu pairs(odd n, n+2)=%llu triples=%llu\n",p1,p2,trip);
  return 0; }
