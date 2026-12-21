// cons8: round-5 constructions (disproof search). Exact integer counts only.
// Modes:
//   dom  <seed> <nrand> <nclimb> <steps>   JOB 1: conditional-certificate domain, subset-sum DP
//   cen  <seed> <L> <nchains> <steps>      JOB 2: nonempty central interval, meet-in-the-middle
//   exh  <L> <M>                           JOB 2b: exhaustive multisets of L weights in 1..M
//   one  w1 w2 ...                         evaluate a single vector (both methods)
// Event: S > sqrt(2N)  <=>  S >= T+1, T = isqrt(2N) (exact).
#include <bits/stdc++.h>
using namespace std;
typedef long long ll; typedef __int128 LL; typedef unsigned long long ull;

static ull rs;
static inline ull rnd(){ ull z=(rs+=0x9e3779b97f4a7c15ULL); z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL; z=(z^(z>>27))*0x94d049bb133111ebULL; return z^(z>>31);}
static inline double U(){ return (rnd()>>11)*(1.0/9007199254740992.0);}
static inline ll RI(ll a,ll b){ return a+(ll)(rnd()%(ull)(b-a+1));}

static ll isqrtLL(LL n){ if(n<=0) return 0; ll x=(ll)sqrtl((long double)n); while((LL)x*x>n) x--; while((LL)(x+1)*(x+1)<=n) x++; return x;}
static string s128(LL v){ if(v==0) return "0"; bool neg=v<0; if(neg) v=-v; string s; while(v>0){ s+=char('0'+(int)(v%10)); v/=10;} if(neg) s+='-'; reverse(s.begin(),s.end()); return s;}

// ---------------- JOB 1 ----------------
struct R1 { bool ok; ull cnt; int L; ll C0,C1,C2,C3; ll sec; double v,d,c,s; int n; bool cen; };
// s >= p/q exactly: sqrt(2N) >= P + (p/q) sqrt(Q)
static bool sge(LL N, LL P, LL Q, ll p, ll q){
  LL X = 2*N*q*q - (LL)q*q*P*P - (LL)p*p*Q; if(X<0) return false;
  long double lx=(long double)X, rhs=4.0L*p*p*q*q*(long double)P*P*(long double)Q;
  if(lx*lx > rhs*1.0000001L) return true; if(lx*lx < rhs*0.9999999L) return false;
  // exact: X^2 >= 4 p^2 q^2 P^2 Q ; use unsigned 128 with care (X < 2^63 assumed here)
  unsigned __int128 a=(unsigned __int128)X*(unsigned __int128)X; unsigned __int128 b=(unsigned __int128)(4*p*p*q*q)*(unsigned __int128)(P*P)*(unsigned __int128)Q; return a>=b;
}
static int domain_of(ll A1,ll A2,const vector<ll>&r,LL Q){ // 0 = out, 1 = branch (c<=3/10,s>=3/10), 2 = branch (3/10<c<=347/1000,s>=7/20)
  if(Q<=0) return 0; if(A2<r[0]||A1<A2) return 0; LL A3=r[0]; LL N=(LL)A1*A1+(LL)A2*A2+Q; LL P=A1+A2;
  if(100*A3*A3<=9*Q){ return sge(N,P,Q,3,10)?1:0; }
  if((LL)1000000*A3*A3<=(LL)347*347*Q){ return sge(N,P,Q,7,20)?2:0; }
  return 0;
}
static vector<ull> dp;
static R1 eval1(ll A1,ll A2,vector<ll> r,bool needdom=true){
  R1 o; o.ok=false; sort(r.rbegin(),r.rend()); int m=r.size(); o.L=m+2;
  if(m<1||m>60||r.back()<1) return o;
  LL Q=0; ll sr=0; for(ll x:r){ Q+=(LL)x*x; sr+=x;}
  if(needdom && !domain_of(A1,A2,r,Q)) return o;
  if(sr>200000) return o;
  dp.assign(sr+1,0); dp[0]=1; ll top=0;
  for(ll w:r){ for(ll k=top;k>=0;k--) if(dp[k]) dp[k+w]+=dp[k]; top+=w; }
  LL N=(LL)A1*A1+(LL)A2*A2+Q; ll T=isqrtLL(2*N); ll d=A1-A2, P=A1+A2; ll c0=T-P;
  ll xs[4]={P,d,-d,-P}; ull cnt=0; ll C0=0,C1=0,C2=0,C3=0, sec=0;
  for(ll k=0;k<=sr;k++){ ull c=dp[k]; if(!c) continue; ll R=2*k-sr; ll aR=R<0?-R:R;
    for(int j=0;j<4;j++){ ll S=R+xs[j]; if(S>=T+1) cnt+=c; else if(S>=T-1) sec+=c; }
    if(aR<=c0) C0+=c; if(aR>=T+1-d) C1+=c; if(aR>=T+1+d) C2+=c; if(aR>=T+1+P) C3+=c; }
  // identity: slack numerator = C0-C1-C2-C3 = 2^m - 2 cnt
  ll lhs=C0-C1-C2-C3; ll rhs=(ll)((1ULL<<m) - 2*cnt);
  if(lhs!=rhs){ fprintf(stderr,"IDENTITY FAIL\n"); exit(3);}
  o.ok=true; o.cnt=cnt; o.C0=C0;o.C1=C1;o.C2=C2;o.C3=C3; o.sec=sec;
  long double h=sqrtl((long double)(2*N))-P, sig=sqrtl((long double)Q);
  o.v=(double)((long double)Q/(h*h)); o.d=(double)(d/h); o.c=(double)(r[0]/sig); o.s=(double)(h/sig);
  o.n=0; for(ll x:r){ LL t=(LL)(x+P); if(t*t>2*N) o.n++; } o.cen=(C0>0); return o;
}
// tail as long double, and exact compare helpers
static long double tl(const R1&o){ return ldexpl((long double)o.cnt,-(o.L)); }
static bool gt(ull c1,int L1,ull c2,int L2){ int Lm=max(L1,L2); unsigned __int128 a=(unsigned __int128)c1<<(Lm-L1), b=(unsigned __int128)c2<<(Lm-L2); return a>b; }
static bool eq8(ull c,int L){ return (unsigned __int128)c*8==((unsigned __int128)1<<L); }

static vector<ll> gen_res(int &gtype){
  int m=RI(9,58); vector<ll> r; gtype=RI(0,5);
  if(gtype==0){ ll M; int t=RI(0,6); ll Ms[7]={1,2,3,5,10,30,100}; M=Ms[t]; for(int i=0;i<m;i++) r.push_back(RI(1,M)); }
  else if(gtype==1){ ll base=RI(1,3); for(int i=0;i<m;i++) r.push_back(base); int k=RI(1,5); for(int i=0;i<k;i++) r[i]=RI(base,base*RI(2,8)); }
  else if(gtype==2){ int nv=RI(2,3); ll vals[3]; for(int j=0;j<nv;j++) vals[j]=RI(1,20); for(int i=0;i<m;i++) r.push_back(vals[RI(0,nv-1)]); }
  else if(gtype==3){ ll B=RI(2,6); for(int i=0;i<m;i++){ int j=RI(0,3); ll x=1; for(int t=0;t<j;t++) x*=B; r.push_back(x*RI(1,2)); } }
  else if(gtype==4){ // equality-ish: ones blocks, 4K ones
    for(int i=0;i<m;i++) r.push_back(1); int k=RI(0,3); for(int i=0;i<k;i++) r[i]=RI(2,4); }
  else { // generic, scaled
    ll sc=RI(5,60); for(int i=0;i<m;i++) r.push_back(max(1LL,(ll)llround(sc*exp(-2.5*U())))); }
  sort(r.rbegin(),r.rend()); return r;
}
static bool pick_leaders(const vector<ll>&r, ll &A1, ll &A2){
  LL Q=0; for(ll x:r) Q+=(LL)x*x; double sig=sqrt((double)Q);
  double sv[]={0.3,0.35,sqrt(2.0/7.0)}; double s; double u=U();
  if(u<0.6) s=sv[RI(0,2)]*(1+ (U()-0.3)*0.04); else s=0.3+U()*1.7;
  double dl; double w=U(); if(w<0.3) dl=0; else if(w<0.45) dl=1+(U()-0.5)*0.1; else if(w<0.6) dl=2+(U()-0.5)*0.1; else dl=U()*3;
  double h=s*sig, d=dl*h, P=(d*d+2*Q-h*h)/(2*h);
  A1=(ll)llround((P+d)/2)+RI(-1,1); A2=(ll)llround((P-d)/2)+RI(-1,1);
  if(U()<0.1) A2=r[0];
  if(A2<r[0]) A2=r[0]; if(A1<A2) A1=A2; return true;
}
static void pr1(const char*tag,ll A1,ll A2,const vector<ll>&r0,const R1&o){
  vector<ll> r=r0; sort(r.rbegin(),r.rend());
  printf("%s tail=%llu/2^%d (=%.12Lf) slack=%lld/2^%d n=%d cen=%d v=%.5f d=%.5f c=%.5f s=%.5f C=(%lld,%lld,%lld,%lld) vec=(%lld,%lld",tag,(unsigned long long)o.cnt,o.L,tl(o),o.C0-o.C1-o.C2-o.C3,o.L-2,o.n,(int)o.cen,o.v,o.d,o.c,o.s,o.C0,o.C1,o.C2,o.C3,A1,A2);
  // compress runs
  for(size_t i=0;i<r.size();){ size_t j=i; while(j<r.size()&&r[j]==r[i]) j++; if(j-i>1) printf(",%lld^%zu",r[i],j-i); else printf(",%lld",r[i]); i=j;} printf(")\n");
}
struct Top { ull cnt; int L; ll A1,A2; vector<ll> r; R1 o; };
static bool distinct_vals=false;
static void addtop(vector<Top>&tp, const Top&t){
  // keep 10 worst distinct by (tail, then smallest slack); dedupe identical vectors
  for(auto&x:tp) if((x.A1==t.A1&&x.A2==t.A2&&x.r==t.r) || (distinct_vals && x.cnt==t.cnt && x.L==t.L)) return;
  tp.push_back(t); sort(tp.begin(),tp.end(),[](const Top&a,const Top&b){ return gt(a.cnt,a.L,b.cnt,b.L) || (!gt(b.cnt,b.L,a.cnt,a.L) && a.L<b.L);} ); if(tp.size()>10) tp.resize(10);
}
static int mode_dom(ull seed,ll nrand,ll nclimb,int steps){
  rs=seed; ll evals=0, indom=0, eq=0, above=0, eqcen=0; ull bestc=0; int bestL=1; vector<Top> top;
  ll bybranch[3]={0,0,0}, inbox=0; // inbox: n=0, v<=7/2, c<=17/50
  ll bn[11]={0}; ull bc[11]={0}; int bL[11]={1,1,1,1,1,1,1,1,1,1,1}; const char* bname[11]={"c~0.30","c~0.34","c~0.347","s~0.30","s~0.35","s~sqrt(2/7)","d~0","d~1","d~2","A2=A3","v in(3.4,3.5]"};
  map<int,ll> byL; ull cbc=0; int cbL=1; ll cbA1=0,cbA2=0; vector<ll> cbr; R1 cbo; ull nbc=0; int nbL=1; ll nbA1=0,nbA2=0; vector<ll> nbr; R1 nbo;
  auto record=[&](ll A1,ll A2,const vector<ll>&r,const R1&o){
    evals++; indom++; byL[o.L]++;
    { bool fl[11]={fabs(o.c-0.3)<0.005, fabs(o.c-0.34)<0.005, fabs(o.c-0.347)<0.003, fabs(o.s-0.3)<0.005, fabs(o.s-0.35)<0.005, fabs(o.s-0.534522)<0.005, fabs(o.d)<0.01, fabs(o.d-1)<0.02, fabs(o.d-2)<0.02, A2==r[0], o.v>3.4&&o.v<=3.5};
      for(int b=0;b<11;b++) if(fl[b]){ bn[b]++; if(gt(o.cnt,o.L,bc[b],bL[b])){ bc[b]=o.cnt; bL[b]=o.L; } } } if(o.n==0 && o.v<=3.5 && o.c<=0.34) inbox++;
    if(eq8(o.cnt,o.L)){ eq++; if(o.cen){ eqcen++; pr1("EQCEN",A1,A2,r,o);} }
    if((unsigned __int128)o.cnt*8>((unsigned __int128)1<<o.L)){ above++; pr1("ABOVE",A1,A2,r,o); fflush(stdout);}
    if(gt(o.cnt,o.L,bestc,bestL)){ bestc=o.cnt; bestL=o.L; }
    if(o.cen && gt(o.cnt,o.L,cbc,cbL)){ cbc=o.cnt; cbL=o.L; cbA1=A1; cbA2=A2; cbr=r; cbo=o; }
    if(!o.cen && !eq8(o.cnt,o.L) && gt(o.cnt,o.L,nbc,nbL)){ nbc=o.cnt; nbL=o.L; nbA1=A1; nbA2=A2; nbr=r; nbo=o; }
    Top t{o.cnt,o.L,A1,A2,r,o}; sort(t.r.rbegin(),t.r.rend());
    if(top.size()<10 || !gt(top.back().cnt,top.back().L,o.cnt,o.L)) addtop(top,t);
  };
  ll tries=0;
  while(indom<nrand){ tries++; int g; vector<ll> r=gen_res(g); ll A1,A2; pick_leaders(r,A1,A2); R1 o=eval1(A1,A2,r); if(!o.ok) continue; bybranch[domain_of(A1,A2,r,0+[&]{LL Q=0;for(ll x:r)Q+=(LL)x*x;return Q;}())]++; record(A1,A2,r,o);}
  printf("random: tries=%lld indom=%lld\n",tries,indom); fflush(stdout);
  ll climbs=0;
  while(climbs<nclimb){ int g; vector<ll> r=gen_res(g); ll A1,A2; pick_leaders(r,A1,A2); R1 o=eval1(A1,A2,r); if(!o.ok) continue; climbs++; record(A1,A2,r,o);
    for(int st=0;st<steps;st++){ ll B1=A1,B2=A2; vector<ll> q=r; int mv=RI(0,7);
      if(mv<=2){ int i=RI(0,q.size()-1); q[i]+=RI(-2,2); if(q[i]<1) q[i]=1; }
      else if(mv==3){ B1+=RI(-2,2);} else if(mv==4){ B2+=RI(-2,2);}
      else if(mv==5){ if(q.size()<58) q.push_back(RI(1,max(1LL,q[0]))); }
      else if(mv==6){ if(q.size()>9) q.erase(q.begin()+RI(0,q.size()-1)); }
      else { B1+=RI(-3,3); B2+=RI(-3,3); int i=RI(0,q.size()-1); q[i]+=RI(-1,1); if(q[i]<1)q[i]=1; }
      R1 p=eval1(B1,B2,q); if(!p.ok) continue; record(B1,B2,q,p);
      bool better = gt(p.cnt,p.L,o.cnt,o.L) || (!gt(o.cnt,o.L,p.cnt,p.L) && (ldexp((double)p.sec,-p.L)>=ldexp((double)o.sec,-o.L) || U()<0.05));
      if(better){ A1=B1;A2=B2;r=q;o=p; } }
  }
  printf("evals=%lld (random %lld + climb) indom=%lld branch1=%lld branch2=%lld(random only) inbox(n=0,v<=3.5,c<=0.34)=%lld eq1/8=%lld eq1/8_with_nonempty_centre=%lld above1/8=%lld\n",evals,nrand,indom,bybranch[1],bybranch[2],inbox,eq,eqcen,above);
  printf("byL:"); for(auto&kv:byL) printf(" %d:%lld",kv.first,kv.second); printf("\n");
  printf("max tail=%llu/2^%d\n",(unsigned long long)bestc,bestL);
  for(int b=0;b<11;b++) printf("BIN %s: n=%lld max=%llu/2^%d (=%.6f)\n",bname[b],bn[b],(unsigned long long)bc[b],bL[b],ldexp((double)bc[b],-bL[b]));
  for(auto&t:top) pr1("TOP",t.A1,t.A2,t.r,t.o);
  if(cbc) pr1("BEST_NONEMPTY_CENTRE",cbA1,cbA2,cbr,cbo);
  if(nbc) pr1("BEST_EMPTY_CENTRE_BELOW_1/8",nbA1,nbA2,nbr,nbo);
  // worst among nonempty centre also tracked separately below via re-run not needed
  return 0;
}

// ---------------- JOB 2 (MITM) ----------------
static vector<ll> sums(const vector<ll>&w){ vector<ll> s(1,0); for(ll x:w){ size_t k=s.size(); s.resize(2*k); for(size_t i=0;i<k;i++){ s[k+i]=s[i]-x; s[i]+=x; } } sort(s.begin(),s.end()); return s; }
// count pairs a+b >= t
static ull cnt_ge(const vector<ll>&A,const vector<ll>&B,ll t){ ull c=0; size_t j=B.size(); // B sorted asc; for a ascending, threshold t-a decreasing
  size_t p=B.size(); for(size_t i=0;i<A.size();i++){ ll need=t-A[i]; while(p>0 && B[p-1]>=need) p--; c+=B.size()-p; } (void)j; return c; }
static ll best_below(const vector<ll>&A,const vector<ll>&B,ll t){ // max a+b <= t
  ll best=LLONG_MIN; size_t p=B.size(); for(size_t i=0;i<A.size();i++){ ll need=t-A[i]; while(p>0 && B[p-1]>need) p--; if(p>0) best=max(best,A[i]+B[p-1]); } return best; }
struct R2 { bool ok; ull cnt; int L; bool cen; int n; ll T; long double gap; long double g1; };
static int obj2=0;
static R2 eval2(vector<ll> w){
  R2 o; o.ok=false; sort(w.rbegin(),w.rend()); int L=w.size(); o.L=L; if(w.back()<1) return o;
  LL N=0; for(ll x:w) N+=(LL)x*x; ll T=isqrtLL(2*N); o.T=T; ll P=w[0]+w[1]; ll c0=T-P; if(c0<0) return o; // h<=0 or centre empty for sure
  vector<ll> r(w.begin()+2,w.end());
  vector<ll> h1(r.begin(),r.begin()+r.size()/2), h2(r.begin()+r.size()/2,r.end());
  auto S1=sums(h1), S2=sums(h2);
  ull cin_=cnt_ge(S1,S2,-c0)-cnt_ge(S1,S2,c0+1); o.cen=cin_>0; if(!o.cen) return o;
  vector<ll> g1(w.begin(),w.begin()+L/2), g2(w.begin()+L/2,w.end());
  auto F1=sums(g1), F2=sums(g2); o.cnt=cnt_ge(F1,F2,T+1); ll bb=best_below(F1,F2,T);
  long double rt=sqrtl((long double)(2*N)); o.gap=(rt-bb)/rt; { ll sr=0; for(ll x:r) sr+=x; o.g1=(rt-(long double)(w[0]-w[1])-(long double)sr)/rt; } if(obj2) o.gap=o.g1;
  o.n=0; for(int i=2;i<L;i++){ LL t=(LL)(w[i]+P); if(t*t>2*N) o.n++; }
  o.ok=true; return o;
}
static void pr2(const char*tag,const vector<ll>&w0,const R2&o){ vector<ll> w=w0; sort(w.rbegin(),w.rend()); printf("%s L=%d tail=%llu/2^%d deficit_from_1/8=%lld n=%d gap=%.3Le vec=(",tag,o.L,(unsigned long long)o.cnt,o.L,(ll)((1ULL<<(o.L-3))-o.cnt),o.n,o.gap); for(size_t i=0;i<w.size();i++) printf(i?",%lld":"%lld",w[i]); printf(")\n"); }
static vector<ll> gen2(int L){
  vector<ll> w; int t=RI(0,3); ll sc=(ll)pow(10.0,3+6*U());
  if(t==0){ for(int i=0;i<L;i++) w.push_back(max(1LL,(ll)(sc*U()))); }
  else { // heads + residual with v-ish structure
    double h=1; int nb=RI(0,2); vector<double> x; for(int i=0;i<nb;i++) x.push_back(1+U()); int m=L-2-nb; double v=U()*min(8.0,(double)m);
    vector<double> y(m); double ss=0; for(int i=0;i<m;i++){ y[i]=pow(U(),t==1?1.0:3.0); ss+=y[i]*y[i]; } for(auto&z:y){ z*=sqrt(v/ss); if(z>1) z=0.999; }
    for(auto z:y) x.push_back(z); double B=0; for(auto z:x) B+=z*z; double d=U()<0.5?0:U()*1.5;
    double s=(d*d+2*B-h*h)/(2*h); // A1+A2
    double a1=(s+d)/2, a2=(s-d)/2; if(a2<1.0) { a2=1.0+U(); a1=a2+d; }
    w.push_back((ll)(a1*sc)); w.push_back((ll)(a2*sc)); for(auto z:x) w.push_back(max(1LL,(ll)(z*sc))); }
  return w;
}
static vector<ll> seedvec;
static int mode_cen(ull seed,int L,ll nchains,int steps){
  rs=seed; ll evals=0, found=0; ull best=0; vector<ll> bw; ll at_eq=0, at_best_def1=0;
  for(ll ch=0; ch<nchains; ch++){
    vector<ll> w; R2 o; int tries=0; do{ if(seedvec.empty()) w=gen2(L); else { w=seedvec; double rel=pow(10.0,-1-7*U()); ll mx=w[0]; while((int)w.size()<L) w.push_back(max(1LL,(ll)(mx*rel*U()))); } o=eval2(w); tries++; evals++; }while(!o.ok && tries<20000); if(!o.ok) continue; found++;
    if(ch<3) pr2("START",w,o);
    for(int st=0;st<steps;st++){
      vector<ll> q=w; int mv=RI(0,3);
      if(mv<=1){ int i=RI(0,L-1); double rel=pow(10.0,-7+6.5*U()); ll dl=max(1LL,(ll)(q[i]*rel)); q[i]+= (rnd()&1)?dl:-dl; if(q[i]<1) q[i]=1; }
      else if(mv==2){ int i=RI(0,L-1), j=RI(0,L-1); double rel=pow(10.0,-7+5*U()); ll dl=max(1LL,(ll)(q[i]*rel)); q[i]+=dl; q[j]-=dl; if(q[j]<1) q[j]=1; }
      else { ll k=RI(2,10); for(auto&x:q) x=x*k+RI(-1,1); for(auto&x:q) if(x<1)x=1; bool big=false; for(auto x:q) if(x>(ll)2e9) big=true; if(big) continue; }
      R2 p=eval2(q); evals++; if(!p.ok) continue;
      if((unsigned __int128)p.cnt*8>=((unsigned __int128)1<<L)){ pr2(p.cnt*8==(1ULL<<L)?"EQCEN":"ABOVE",q,p); fflush(stdout);}
      if(p.cnt>o.cnt || (p.cnt==o.cnt && (p.gap<=o.gap || U()<0.02))){ w=q; o=p; }
      if(p.cnt>best){ best=p.cnt; bw=q; }
    }
    if(o.cnt*8==(1ULL<<L)) at_eq++; if(o.cnt+1==(1ULL<<(L-3))) at_best_def1++;
  }
  printf("L=%d chains=%lld started=%lld evals=%lld best=%llu/2^%d (1/8 - %lld/2^%d) chains_ending_at_1/8-2^-L=%lld chains_ending_at_1/8=%lld\n",L,nchains,found,evals,(unsigned long long)best,L,(ll)((1ULL<<(L-3))-best),L,at_best_def1,at_eq);
  if(!bw.empty()){ R2 o=eval2(bw); pr2("BEST",bw,o);} return 0;
}
// ---------------- JOB 2b exhaustive ----------------
static int mode_exh(int L,int M){
  vector<int> w(L,M); ll tot=0, cen=0; ull bestc=0; vector<int> bw; ull bestall=0; vector<int> bwall; map<ull,ll> hist;
  vector<ull> D;
  // enumerate nonincreasing sequences w[0]>=...>=w[L-1]>=1
  function<void(int,int)> rec=[&](int pos,int mx){
    if(pos==L){ tot++; ll sr=0; LL N=0; for(int x:w){ sr+=x; N+=x*x; } ll T=isqrtLL(2*N);
      D.assign(sr+1,0); D[0]=1; ll top=0; for(int x:w){ for(ll k=top;k>=0;k--) if(D[k]) D[k+x]+=D[k]; top+=x; }
      ull c=0; for(ll k=0;k<=sr;k++){ ll S=2*k-sr; if(S>=T+1) c+=D[k]; }
      if(c>bestall){bestall=c; bwall=w;}
      ll P=w[0]+w[1], c0=T-P; if(c0<0) return; // central empty
      // residual distribution
      ll rr=sr-P; D.assign(rr+1,0); D[0]=1; top=0; for(int i=2;i<L;i++){ int x=w[i]; for(ll k=top;k>=0;k--) if(D[k]) D[k+x]+=D[k]; top+=x; }
      bool ne=false; for(ll k=0;k<=rr;k++){ ll R=2*k-rr; if(D[k] && R>=-c0 && R<=c0){ ne=true; break;} }
      if(!ne) return; cen++; hist[(1ULL<<(L-3))-c]++; if(c>bestc){ bestc=c; bw=w; } return; }
    for(int x=mx;x>=1;x--){ w[pos]=x; rec(pos+1,x);} };
  rec(0,M);
  printf("exh L=%d M=%d vectors=%lld nonempty_centre=%lld max_all=%llu/2^%d max_nonempty=%llu/2^%d (deficit %lld)\n",L,M,tot,cen,(unsigned long long)bestall,L,(unsigned long long)bestc,L,(ll)((1ULL<<(L-3))-bestc));
  printf(" nonempty deficit histogram (smallest 5):"); int k=0; for(auto&kv:hist){ if(k++>=5) break; printf(" %lld:%lld",(ll)kv.first,kv.second);} printf("\n");
  printf(" witness_nonempty=("); for(size_t i=0;i<bw.size();i++) printf(i?",%d":"%d",bw[i]); printf(")\n");
  printf(" witness_all=("); for(size_t i=0;i<bwall.size();i++) printf(i?",%d":"%d",bwall[i]); printf(")\n");
  return 0;
}
// ---------------- JOB 3: perturbations of sharp examples ----------------
static int mode_pert(ull seed,ll scale,ll rad,ll nsamp,int maxapp,const vector<ll>&base){
  rs=seed; ll ncen=0; ull cbest=0; int cL=1; vector<ll> cw; ll ev=0, eq=0, above=0; ull bestc=0; int bestL=1; vector<ll> bw; long double bestgap=1e9; vector<ll> gw; ull gcnt=0; int gL=0;
  for(ll t=0;t<nsamp;t++){
    vector<ll> w; for(ll x:base) w.push_back(x*scale+RI(-rad,rad));
    int k=(t%4==0)?0:RI(0,maxapp); for(int j=0;j<k;j++) w.push_back(RI(1,max(1LL,(ll)(scale*pow(10.0,-3*U())))));
    for(auto&x:w) if(x<1) x=1; sort(w.rbegin(),w.rend()); int L=w.size();
    LL N=0; for(ll x:w) N+=(LL)x*x; ll T=isqrtLL(2*N);
    vector<ll> g1(w.begin(),w.begin()+L/2), g2(w.begin()+L/2,w.end()); auto F1=sums(g1), F2=sums(g2);
    ull c=cnt_ge(F1,F2,T+1); ll bb=best_below(F1,F2,T); ev++;
    long double rt=sqrtl((long double)(2*N)), gap=(rt-bb)/rt;
    if((unsigned __int128)c*8>((unsigned __int128)1<<L)){ above++; printf("ABOVE %llu/2^%d (",(unsigned long long)c,L); for(auto x:w) printf("%lld,",x); printf(")\n"); fflush(stdout);} 
    bool cenne=false; { ll P=w[0]+w[1], c0=T-P; if(c0>=0){ vector<ll> r(w.begin()+2,w.end()); vector<ll> h1(r.begin(),r.begin()+r.size()/2), h2(r.begin()+r.size()/2,r.end()); auto S1=sums(h1),S2=sums(h2); cenne = cnt_ge(S1,S2,-c0)-cnt_ge(S1,S2,c0+1) > 0; } }
    if(cenne){ ncen++; if(gt(c,L,cbest,cL)){ cbest=c; cL=L; cw=w; } }
    if(cenne && (unsigned __int128)c*8==((unsigned __int128)1<<L)){ printf("EQCEN %llu/2^%d (",(unsigned long long)c,L); for(auto x:w) printf("%lld,",x); printf(")\n"); fflush(stdout); }
    if((unsigned __int128)c*8==((unsigned __int128)1<<L)){ eq++; if(gap<bestgap){ bestgap=gap; gw=w; gcnt=c; gL=L; } }
    if(gt(c,L,bestc,bestL)){ bestc=c; bestL=L; bw=w; }
  }
  printf("pert scale=%lld rad=%lld samples=%lld maxapp=%d eq1/8=%lld above=%lld max=%llu/2^%d\n",scale,rad,ev,maxapp,eq,above,(unsigned long long)bestc,bestL);
  printf(" max witness=("); for(auto x:bw) printf("%lld,",x); printf(")\n");
  printf(" nonempty-centre samples=%lld max=%llu/2^%d witness=(",ncen,(unsigned long long)cbest,cL); for(auto x:cw) printf("%lld,",x); printf(")\n");
  if(!gw.empty()){ printf(" nearest miss at 1/8 (smallest (sqrt2N - maxS<=sqrt2N)/sqrt2N = %.3Le, tail %llu/2^%d) =(",bestgap,(unsigned long long)gcnt,gL); for(auto x:gw) printf("%lld,",x); printf(")\n"); }
  return 0;
}
static int mode_exhdom(int L,int M){
  vector<ll> w(L,M); ll tot=0, dom=0; ull bc=0; int bL=1; vector<ll> bw; R1 bo; bo.ok=false;
  function<void(int,ll)> rec=[&](int pos,ll mx){
    if(pos==L){ tot++; vector<ll> r(w.begin()+2,w.end()); R1 o=eval1(w[0],w[1],r,true); if(!o.ok) return; dom++;
      if((unsigned __int128)o.cnt*8>=((unsigned __int128)1<<o.L)) pr1("GE1/8",w[0],w[1],r,o);
      if(gt(o.cnt,o.L,bc,bL)){ bc=o.cnt; bL=o.L; bw=w; bo=o; } return; }
    for(ll x=mx;x>=1;x--){ w[pos]=x; rec(pos+1,x);} };
  rec(0,M);
  printf("exhdom L=%d M=%d vectors=%lld in_domain=%lld max=%llu/2^%d\n",L,M,tot,dom,(unsigned long long)bc,bL);
  if(bo.ok){ vector<ll> r(bw.begin()+2,bw.end()); pr1(" witness",bw[0],bw[1],r,bo);} return 0;
}
int main(int argc,char**argv){
  if(argc<2) return 1; string m=argv[1];
  if(m=="dom"||m=="domv"){ distinct_vals=(m=="domv"); } if(m=="dom"||m=="domv") return mode_dom(strtoull(argv[2],0,10),atoll(argv[3]),atoll(argv[4]),atoi(argv[5]));
  if(m=="cen1"){ obj2=1; m="cen"; } if(m=="cen"){ for(int i=6;i<argc;i++) seedvec.push_back(atoll(argv[i])); } if(m=="cen") return mode_cen(strtoull(argv[2],0,10),atoi(argv[3]),atoll(argv[4]),atoi(argv[5]));
  if(m=="pert"){ vector<ll> b; for(int i=7;i<argc;i++) b.push_back(atoll(argv[i])); return mode_pert(strtoull(argv[2],0,10),atoll(argv[3]),atoll(argv[4]),atoll(argv[5]),atoi(argv[6]),b); }
  if(m=="exhdom") return mode_exhdom(atoi(argv[2]),atoi(argv[3]));
  if(m=="exh") return mode_exh(atoi(argv[2]),atoi(argv[3]));
  if(m=="one"){ vector<ll> w; for(int i=2;i<argc;i++) w.push_back(atoll(argv[i])); sort(w.rbegin(),w.rend());
    vector<ll> r(w.begin()+2,w.end()); R1 o=eval1(w[0],w[1],r,false); if(o.ok) pr1("DP",w[0],w[1],r,o);
    if(w.size()<=40){ R2 p=eval2(w); if(p.ok) pr2("MITM(cen)",w,p); else printf("MITM: centre empty or h<=0\n"); } return 0; }
  return 1;
}
