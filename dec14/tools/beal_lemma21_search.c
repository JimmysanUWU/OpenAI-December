/* Independent re-implementation of Beal paper Lemma 2.1 (finite computation).
   Written from the lemma's statement only, before reading direct.cpp.
   S = {1} u {b^e < 2^57 : b>=2, e>=4}; T = S u {b^3 : 1<=b, b^3 < 2^57}.
   For u<=v in S, test w=u+v and w=v-u for membership in T.
   Paper: |S|=23299, |T|=546773, 271433350 pairs, hits 167 (u+v) and 258 (v-u), primitive 0. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned long long u64;
static int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b;return x<y?-1:x>y;}
static u64 *H; static u64 HM;
static void ins(u64 x){u64 h=(x*0x9E3779B97F4A7C15ULL)&HM;while(H[h]&&H[h]!=x)h=(h+1)&HM;H[h]=x;}
static int has(u64 x){if(!x)return 0;u64 h=(x*0x9E3779B97F4A7C15ULL)&HM;while(H[h]){if(H[h]==x)return 1;h=(h+1)&HM;}return 0;}
static u64 g(u64 a,u64 b){while(b){u64 t=a%b;a=b;b=t;}return a;}
int main(void){
  const u64 N=1ULL<<57;
  u64 *S=malloc(sizeof(u64)*100000); size_t ns=0; S[ns++]=1;
  for(u64 b=2;;b++){ unsigned __int128 p=(unsigned __int128)b*b*b*b; if(p>=N)break;
    while(p<N){S[ns++]=(u64)p; p*=b;} }
  qsort(S,ns,sizeof(u64),cmp); size_t k=0; for(size_t i=0;i<ns;i++) if(!k||S[i]!=S[k-1]) S[k++]=S[i]; ns=k;
  HM=(1ULL<<21)-1; H=calloc(HM+1,sizeof(u64));
  for(size_t i=0;i<ns;i++) ins(S[i]);
  size_t nt=ns; for(u64 b=1;;b++){unsigned __int128 c=(unsigned __int128)b*b*b; if(c>=N)break; if(!has((u64)c)){ins((u64)c);nt++;}}
  printf("|S|=%zu |T|=%zu pairs=%llu\n",ns,nt,(u64)ns*(ns+1)/2);
  u64 hs=0,hd=0,ps=0,pd=0;
  for(size_t i=0;i<ns;i++){u64 u=S[i]; for(size_t j=i;j<ns;j++){u64 v=S[j];
    if(has(u+v)){hs++; if(g(u,v)==1){ps++; printf("PRIM SUM %llu %llu\n",u,v);}}
    if(has(v-u)){hd++; if(g(u,v)==1){pd++; printf("PRIM DIFF %llu %llu\n",u,v);}}}}
  printf("u+v hits=%llu primitive=%llu\nv-u hits=%llu primitive=%llu\n",hs,ps,hd,pd);
  printf("%s\n",(ns==23299&&nt==546773&&hs==167&&hd==258&&ps==0&&pd==0)?"PASS matches paper":"FAIL mismatch");
  return 0;}
