// Independent implementation (shares no code with dips.c): every term is computed by direct modular
// exponentiation c^{k(k-1)/2} mod m, and collisions are detected with a byte bitmap.
// usage: ./verify_pow C M NCAP n1 n2 ...   -> "c= n= D=" (D=-1: not found with m <= M)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned long long u64;
static u64 pm(u64 b,u64 e,u64 m){u64 r=1%m;b%=m;while(e){if(e&1)r=(unsigned __int128)r*b%m;b=(unsigned __int128)b*b%m;e>>=1;}return r;}
int main(int argc,char**argv){
  if(argc<5){fprintf(stderr,"usage: %s C M NCAP n...\n",argv[0]);return 1;}
  long c=atol(argv[1]); long M=atol(argv[2]); long NCAP=atol(argv[3]);
  int*g=malloc((M+1)*sizeof(int));
  #pragma omp parallel
  { unsigned char*bm=malloc(M+1);
    #pragma omp for schedule(dynamic,64)
    for(long m=1;m<=M;m++){ memset(bm,0,m); u64 cm=(u64)(((c%m)+m)%m); long k;
      for(k=1;k<=NCAP;k++){ u64 v=pm(cm,(u64)k*(k-1)/2,m); if(bm[v])break; bm[v]=1; }
      g[m]=k-1; }
    free(bm);}
  for(int i=4;i<argc;i++){ long n=atol(argv[i]); long D=-1; for(long m=1;m<=M;m++) if(g[m]>=n){D=m;break;}
    printf("c=%ld n=%ld D=%ld\n",c,n,D); }
}
