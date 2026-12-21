/* cons3_enum: exact strict-tail counter for  prefix + nonincreasing tail multiset.
   For each prefix line on stdin (positive ints, may be empty) enumerate every
   nonincreasing list t_1>=...>=t_l of values from V with Lmin<=l<=Lmax and count
     c = #{e : y = w.e > 0, y^2 > 2 sum w^2},  w = prefix ++ t.
   Disproof iff c > 2^(n-3) (n>=3).  Exact uint64 / __int128 arithmetic, n<=60.
   Method: subset-coefficient prefix sums P at internal nodes; the last up to 3
   weights are added by inclusion: c = sum_{S subset last} P[J - sum S],
   J = (W - T)//2, T = isqrt(2Q)+1.
   usage: cons3_enum V(comma list) Lmin Lmax [maxeqprint]  < prefixes      */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
typedef unsigned long long u64; typedef __int128 i128;
static int V[16384], nv, Lmin, Lmax, maxeqp = 50;
static int pre[64], npre; static int cur[64];
static u64 *P[70]; static long long Wd[70], Qd[70]; static int WMAX;
static u64 nlists=0, neq=0, ndis=0, eqprinted=0; static u64 hashe=1469598103934665603ULL;
#define TOPK 12
typedef struct { u64 c; int n; int len; int w[64]; } rec;
static rec top[TOPK]; static int ntop=0;
static u64 isq(u64 x){ u64 r=(u64)sqrtl((long double)x); while(r*r>x) r--; while((r+1)*(r+1)<=x) r++; return r; }
static inline u64 Pat(u64 *p, long long i, long long W){ if(i<0) return 0; if(i>W) i=W; return p[i]; }
/* ratio c/2^(n-3): compare a vs b */
static int better(u64 c1,int n1,u64 c2,int n2){ return (i128)c1<<(n2) > (i128)c2<<(n1); }
static u64 fh[4]; static int maxfp=40, fprinted=0;
static void report(u64 c, int n, int len){
  nlists++;
  if(n<3) return;
  u64 half = 1ULL<<(n-3);
  if(c>half){ ndis++; printf("DISPROOF c=%llu n=%d w=",c,n); for(int i=0;i<len;i++) printf("%d ",cur[i]); printf("\n"); fflush(stdout); return; }
  if(c==half){ neq++;
    { long long W=0,Q=0; for(int i=0;i<len;i++){W+=cur[i];Q+=(long long)cur[i]*cur[i];}
      long long J=(W-(long long)isq(2*Q)-1)/2; int f=0; for(int i=0;i<len && f<3;i++) if(cur[i]>J) f++;
      fh[f]++; if(f<2 && fprinted<maxfp){ fprinted++; printf("EQFEW f=%d n=%d w=",f,n); for(int i=0;i<len;i++) printf("%d ",cur[i]); printf("\n"); } } for(int i=0;i<len;i++){ hashe^=(u64)cur[i]; hashe*=1099511628211ULL;} hashe^=0xff; hashe*=1099511628211ULL;
    if(eqprinted<(u64)maxeqp && n>=6){ eqprinted++; printf("EQ n=%d w=",n); for(int i=0;i<len;i++) printf("%d ",cur[i]); printf("\n"); }
    return; }
  if(c==0) return;
  /* keep top by ratio */
  int pos=-1;
  if(ntop<TOPK) pos=ntop++;
  else { int worst=0; for(int i=1;i<TOPK;i++) if(better(top[worst].c,top[worst].n,top[i].c,top[i].n)) worst=i;
         if(better(c,n,top[worst].c,top[worst].n)) pos=worst; }
  if(pos>=0){ top[pos].c=c; top[pos].n=n; top[pos].len=len; memcpy(top[pos].w,cur,sizeof(int)*len); }
}
/* node at tail-depth d with arrays P[d] (prefix sums of coeffs) over W=Wd[d] */
static void leaf_ext(int d, int base, int maxidx){
  /* lists of length d+r, r=1..3 extra weights from V[idx>=maxidx] (nonincreasing => index nondecreasing) */
  u64 *p=P[d]; long long W0=Wd[d], Q0=Qd[d];
  int n0 = npre + d;
  for(int i=maxidx;i<nv;i++){ int u=V[i];
    if(d==0 && d+1>=Lmin && d+1<=Lmax){ long long W=W0+u, Q=Q0+(long long)u*u; long long T=isq(2*Q)+1;
      cur[base]=u; u64 c=0; if(W>=T){ long long J=(W-T)/2; c=Pat(p,J,W0)+Pat(p,J-u,W0);} report(c,n0+1,base+1);} 
    if(d+2>Lmax) continue;
    for(int j=i;j<nv;j++){ int v=V[j];
      if(d==0 && d+2>=Lmin){ long long W=W0+u+v, Q=Q0+(long long)u*u+(long long)v*v; long long T=isq(2*Q)+1;
        cur[base]=u; cur[base+1]=v; u64 c=0; if(W>=T){ long long J=(W-T)/2; c=Pat(p,J,W0)+Pat(p,J-u,W0)+Pat(p,J-v,W0)+Pat(p,J-u-v,W0);} report(c,n0+2,base+2);} 
      if(d+3>Lmax) continue;
      for(int k=j;k<nv;k++){ int x=V[k];
        if(d+3>=Lmin){ long long W=W0+u+v+x, Q=Q0+(long long)u*u+(long long)v*v+(long long)x*x; long long T=isq(2*Q)+1;
          cur[base]=u; cur[base+1]=v; cur[base+2]=x; u64 c=0; if(W>=T){ long long J=(W-T)/2;
            c=Pat(p,J,W0)+Pat(p,J-u,W0)+Pat(p,J-v,W0)+Pat(p,J-x,W0)+Pat(p,J-u-v,W0)+Pat(p,J-u-x,W0)+Pat(p,J-v-x,W0)+Pat(p,J-u-v-x,W0);}
          report(c,n0+3,base+3);} } } }
}
static u64 *coef; 
static void rec_node(int d, int minidx){
  /* P[d] valid. evaluate lists of length d+1..d+3 ending here, then recurse with arrays to depth d+1 */
  leaf_ext(d, npre+d, minidx);
  if(d+4>Lmax) return;   /* deeper array nodes only needed if lists of length >= d+4 exist */
  for(int i=minidx;i<nv;i++){ int u=V[i];
    long long W0=Wd[d], W=W0+u; u64 *p=P[d], *q=P[d+1];
    /* coeff c[j] = p[j]-p[j-1]; new coeff c'[j]=c[j]+c[j-u]; prefix q[j]=p[j]+p[j-u] */
    for(long long j=0;j<=W;j++){ q[j]=Pat(p,j,W0)+Pat(p,j-u,W0); }
    Wd[d+1]=W; Qd[d+1]=Qd[d]+(long long)u*u; cur[npre+d]=u;
    rec_node(d+1,i);
  }
}
int main(int argc,char**argv){
  if(argc<4){fprintf(stderr,"usage\n");return 1;}
  char *s=strdup(argv[1]); for(char*t=strtok(s,",");t;t=strtok(NULL,",")) V[nv++]=atoi(t);
  for(int i=0;i<nv;i++) for(int j=i+1;j<nv;j++) if(V[j]>V[i]){int t=V[i];V[i]=V[j];V[j]=t;}
  if(nv>16000){ fprintf(stderr,"too many values\n"); return 2; }
  Lmin=atoi(argv[2]); Lmax=atoi(argv[3]); if(argc>4) maxeqp=atoi(argv[4]);
  char line[4096]; u64 nprefix=0;
  while(fgets(line,sizeof line,stdin)){
    npre=0; char*t=strtok(line," \t\n"); while(t){ pre[npre++]=atoi(t); t=strtok(NULL," \t\n"); }
    if(npre+Lmax>60){ fprintf(stderr,"n>60 unsupported\n"); return 2; }
    long long W=0,Q=0; for(int i=0;i<npre;i++){W+=pre[i];Q+=(long long)pre[i]*pre[i]; cur[i]=pre[i];}
    long long WM=W+(long long)Lmax*V[0]+1;
    if(WM>WMAX){ for(int d=0;d<=Lmax+1;d++){ free(P[d]); P[d]=malloc(sizeof(u64)*(WM+1)); } WMAX=WM; }
    /* prefix coeffs */
    u64 *c=calloc(W+1,sizeof(u64)); c[0]=1; long long Wc=0;
    for(int i=0;i<npre;i++){ for(long long j=Wc;j>=0;j--) if(c[j]) c[j+pre[i]]+=c[j]; Wc+=pre[i]; }
    u64 acc=0; for(long long j=0;j<=W;j++){acc+=c[j]; P[0][j]=acc;} free(c);
    Wd[0]=W; Qd[0]=Q; nprefix++;
    if(Lmin==0){ long long T=isq(2*Q)+1; u64 cc=0; if(W>=T) cc=Pat(P[0],(W-T)/2,W); report(cc,npre,npre); }
    rec_node(0,0);
  }
  printf("SUMMARY prefixes=%llu lists=%llu disproofs=%llu equality=%llu eqhash=%016llx\n",nprefix,nlists,ndis,neq,hashe);
  printf("FORCED equality cases by #forced coords (w_i > J): f0=%llu f1=%llu f2=%llu f>=3=%llu\n",fh[0],fh[1],fh[2],fh[3]);
  /* sort top */
  for(int i=0;i<ntop;i++) for(int j=i+1;j<ntop;j++) if(better(top[j].c,top[j].n,top[i].c,top[i].n)){rec t=top[i];top[i]=top[j];top[j]=t;}
  for(int i=0;i<ntop;i++){ printf("NEAR c=%llu 2^(n-3)=%llu deficit=%llu ratio=%.9f n=%d w=",top[i].c,1ULL<<(top[i].n-3),(1ULL<<(top[i].n-3))-top[i].c,(double)top[i].c/(double)(1ULL<<(top[i].n-3)),top[i].n);
    for(int k=0;k<top[i].len;k++) printf("%d ",top[i].w[k]); printf("\n"); }
  return 0;
}
