// D(c,n) for n <= N by exhaustive search over all moduli m <= MMAX = F*N + 1000.
// For each m: g(m) = longest run c^{T_1},...,c^{T_k} (T_k = k(k-1)/2) with no collision mod m,
// computed by the multiplicative recurrence c^{T_{k+1}} = c^{T_k} * c^k.
// D(c,n) = min{ m : g(m) >= n }.
// usage: ./dips C N RATIO_MAX F [n1 n2 ...]
//   prints (a) the last n of each plateau of D with D/n < RATIO_MAX, with D factored,
//          (b) "Q c= n= D=" for each queried n (D=-1: not found with m <= MMAX).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned long long u64;
int main(int argc,char**argv){
  if(argc<5){fprintf(stderr,"usage: %s C N RATIO_MAX F [n...]\n",argv[0]);return 1;}
  long c=atol(argv[1]); int N=atoi(argv[2]); double U=atof(argv[3]); double F=atof(argv[4]);
  int MMAX=(int)(F*N)+1000; int*cm=calloc(MMAX+1,sizeof(int));
  #pragma omp parallel
  { uint32_t*st=calloc(MMAX+1,4);
    #pragma omp for schedule(dynamic,64)
    for(int m=1;m<=MMAX;m++){ u64 cc=((c%m)+m)%m; u64 x=1%m,pw=cc; int k;
      for(k=1;k<=N;k++){ if(st[x]==(uint32_t)m)break; st[x]=m; x=(x*pw)%m; pw=(pw*cc)%m; }
      cm[m]=k-1; }
    free(st);}
  int*D=calloc(N+2,sizeof(int)); int best=0;
  for(int m=1;m<=MMAX;m++) if(cm[m]>best){for(int n=best+1;n<=cm[m]&&n<=N;n++)D[n]=m;best=cm[m];}
  int un=0; for(int n=1;n<=N;n++) if(!D[n]) un++;
  printf("c=%ld N=%d MMAX=%d unassigned=%d\n",c,N,MMAX,un);
  for(int n=2;n<=N;n++){ if(!D[n])continue; if((n==N||D[n+1]!=D[n]) && (double)D[n]/n<U){
      int m=D[n],r=m; printf("n=%d D=%d ratio=%.4f  D=",n,m,(double)m/n);
      for(int p=2;(long)p*p<=r;p++) while(r%p==0){printf("%d*",p);r/=p;} if(r>1)printf("%d",r);
      int q=m-1,a=0; while(q%2==0){q/=2;a++;} printf("  D-1=2^%d*%d\n",a,q);} }
  for(int i=5;i<argc;i++){ int n=atoi(argv[i]); printf("Q c=%ld n=%d D=%d\n",c,n,(n>=1&&n<=N&&D[n])?D[n]:-1); }
}
