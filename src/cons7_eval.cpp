// cons7: exact random falsification of Pr(sum w_i e_i > sqrt2 |w|) <= 1/8 restricted to n in {0,1,2}.
// All decisions in exact integer arithmetic (int64 / __int128). Doubles only for v-binning / scoring.
// Modes:
//   cons7_eval check            : read lines "L w1 .. wL" from stdin, print "cnt L ncls hcls cmin" per line
//   cons7_eval run G SEED NACC LMAX [ADVFRAC]
//       G in 0..7 = i.i.d. generators; G = 8 = adversarial hill-climb (NACC = number of evaluations)
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <vector>
#include <algorithm>
#include <map>
#include <string>
using namespace std;
typedef long long ll; typedef __int128 LL; typedef unsigned long long ull;

static ull rs;
static inline ull rnd(){ ull z=(rs+=0x9E3779B97F4A7C15ULL); z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31);}
static inline ll ri(ll a, ll b){ return a + (ll)(rnd() % (ull)(b-a+1)); }   // uniform in [a,b]
static inline double ru(){ return (rnd()>>11) * (1.0/9007199254740992.0); }

static ll isqrt128(LL x){ ll r=(ll)sqrtl((long double)x); while((LL)r*r > x) r--; while((LL)(r+1)*(r+1) <= x) r++; return r; }

// sorted subset sums of v[0..k)
static void subsums(const ll* v, int k, vector<ll>& out){
  out.assign(1,0); vector<ll> a,b;
  for(int i=0;i<k;i++){ size_t m=out.size(); a=out; b.resize(m); for(size_t j=0;j<m;j++) b[j]=out[j]+v[i];
    out.resize(2*m); merge(a.begin(),a.end(),b.begin(),b.end(),out.begin()); }
}
struct Res { ll cnt; int L; int ncls; bool hpos; double v; double gap; };
// count sign patterns with S >= t where t = isqrt(2N2)+1  (<=> S>0 and S^2>2N2)
// via subsets P (sign +): S = 2 sum(P) - W >= t <=> sum(P) >= K := ceil((t+W)/2)
static vector<ll> A_,B_;
static ll count_hits(const vector<ll>& w, double* gapout){
  int L=w.size(); LL N2=0; ll W=0; for(ll x:w){N2+=(LL)x*x; W+=x;}
  ll t=isqrt128(2*N2)+1; ll s=t+W; ll K = (s>=0)? (s+1)/2 : -((-s)/2);
  int k1=L/2; subsums(w.data(),k1,A_); subsums(w.data()+k1,L-k1,B_);
  ll cnt=0; long j=(long)B_.size()-1; ll best=-(1LL<<62);
  // for each a ascending, count b >= K-a ; j decreasing pointer
  long jb=(long)B_.size()-1; (void)jb;
  size_t p=B_.size();
  for(size_t i=0;i<A_.size();i++){ ll need=K-A_[i]; while(p>0 && B_[p-1]>=need) p--; cnt+= (ll)(B_.size()-p); if(p>0){ ll sm=A_[i]+B_[p-1]; if(sm>best) best=sm; } }
  (void)j;
  if(gapout){ // largest subset sum below K -> signed sum S=2*best-W ; gap = (sqrt(2N2)-S)/sqrt(N2)
    double S=2.0*best-W; double nn=sqrt((double)N2); *gapout = (best>-(1LL<<61))? (sqrt(2.0)*nn - S)/nn : 9.0; }
  return cnt;
}
// classify: sorted desc copy a. returns ncls, hpos, v (double), and residual hits
static void classify(const vector<ll>& w, int& ncls, bool& hpos, double& v){
  vector<ll> a=w; sort(a.begin(),a.end(),greater<ll>()); int L=a.size();
  LL N2=0; for(ll x:a) N2+=(LL)x*x; LL A=a[0]+a[1];
  hpos = (A*A < 2*N2); ncls=0; LL small2=0;
  if(!hpos){ v=0; ncls=-1; return; }
  for(int i=2;i<L;i++){ LL s=A+a[i]; if(s*s > 2*N2) ncls++; else small2 += (LL)a[i]*a[i]; }
  long double n2=(long double)N2, AA=(long double)A; long double h = (2*n2 - AA*AA)/(sqrtl(2*n2)+AA);
  v = (double)((long double)small2/(h*h));
}
// central interval: exists residual signs with (|R|+a1+a2)^2 <= 2N2 ?  returns 1 if nonempty (=> Pr(|R|<=h)>0)
static int central_nonempty(const vector<ll>& w){
  vector<ll> a=w; sort(a.begin(),a.end(),greater<ll>()); int L=a.size(); LL N2=0; for(ll x:a) N2+=(LL)x*x; LL A=a[0]+a[1];
  vector<ll> r(a.begin()+2,a.end()); int m=r.size(); ll Rs=0; for(ll x:r) Rs+=x;
  // R = 2*sum(P) - Rs ; minimise |R| : find subset sum closest to Rs/2
  vector<ll> X,Y; int k=m/2; subsums(r.data(),k,X); subsums(r.data()+k,m-k,Y);
  ll bestabs=(1LL<<62);
  for(ll x:X){ // R = 2(x+y)-Rs ; first y with 2y >= Rs-2x, and its predecessor
    ll T2=Rs-2*x; auto it=lower_bound(Y.begin(),Y.end(),T2,[](ll y,ll T){return 2*y<T;});
    if(it!=Y.end()){ ll R=2*(x+*it)-Rs; if(llabs(R)<bestabs) bestabs=llabs(R); }
    if(it!=Y.begin()){ --it; ll R=2*(x+*it)-Rs; if(llabs(R)<bestabs) bestabs=llabs(R); }
  }
  // brute safety for small m
  if(m<=12){ ll b2=(1LL<<62); for(int msk=0;msk<(1<<m);msk++){ ll R=0; for(int i=0;i<m;i++) R+= (msk>>i&1)? r[i]:-r[i]; if(llabs(R)<b2) b2=llabs(R);} bestabs=b2; }
  LL s=A+bestabs; return (s*s <= 2*N2)?1:0;
}

// ---------------- generators ----------------
static const ll MS[]={3,5,10,30,100,1000,10000,100000,1000000};
static int pickL(int lmax){ if(lmax>16 && ru()<0.15) return (int)ri(17,lmax); return (int)ri(3,min(16,lmax)); }
static ll scaleM(){ return MS[ri(0,8)]; }
static double logu(double lo,double hi){ return exp(log(lo)+ru()*(log(hi)-log(lo))); }

static const vector<vector<ll>> EQ = {{1,1,1},{15,15,5,2},{5,5,3,1},{10,10,3,1},{7,7,3,3,3,1}};
static vector<ll> kk1(ll K, int m){ vector<ll> v={K,K}; for(int i=0;i<m;i++) v.push_back(1); return v; }

static void gen(int g, int lmax, vector<ll>& w){
  w.clear(); int L=pickL(lmax);
  switch(g){
  case 0: { ll M=scaleM(); bool z=ru()<0.1; for(int i=0;i<L;i++) w.push_back(ri(z?0:1,M)); break; }
  case 1: { // two heads + scaled residual
    ll M=ri(0,1)? 1000000: (ll)ri(100,100000); ll a1=ri(M/2,M); double f; double u=ru();
    if(u<0.2) f=0; else if(u<0.5) f=ru()*0.01; else if(u<0.8) f=ru()*0.3; else f=ru();
    ll a2=max<ll>(1,a1-(ll)(f*a1)); w.push_back(a1); w.push_back(a2);
    double s=logu(1e-3,1.2); for(int i=2;i<L;i++) w.push_back(max<ll>(0,llround(a1*s*ru()*(ru()<0.5?1:ru()))));
    break; }
  case 2: { // few-valued residuals: 1..3 values with multiplicities, many equal weights
    ll M=ri(0,2)? 1000000: ri(10,1000); ll a1=ri(M/2,M); double u=ru(); ll a2 = u<0.4? a1 : max<ll>(1,a1-(ll)(a1*ru()*(u<0.7?0.02:0.6)));
    w.push_back(a1); w.push_back(a2); int nv=ri(1,3); ll vals[3]; for(int j=0;j<nv;j++) vals[j]=max<ll>(1,llround(a1*logu(1e-3,1.0)));
    for(int i=2;i<L;i++) w.push_back(vals[ri(0,nv-1)]);
    break; }
  case 3: { // residual steps just below/above h: solve (1-2k)b^2+2Ab+A^2-2Q=0 for k equal entries b ~ h
    ll M=ri(0,1)?1000000:ri(50,100000); ll a1=ri(M/2,M); ll a2= ru()<0.3? a1 : max<ll>(1,a1-(ll)(a1*ru()*0.5));
    int k=ri(1,3); int rest=L-2-k; if(rest<0){k=L-2; rest=0;}
    vector<ll> r; double sc=logu(1e-3,0.5); int nv=ri(1,3); ll vals[3]; for(int j=0;j<nv;j++) vals[j]=max<ll>(0,llround(a1*sc*ru()));
    for(int i=0;i<rest;i++) r.push_back(ru()<0.5? vals[ri(0,nv-1)] : max<ll>(0,llround(a1*sc*ru())));
    double Q=(double)a1*a1+(double)a2*a2; for(ll x:r) Q+=(double)x*x; double A=(double)a1+a2;
    double qa=1-2.0*k, qb=2*A, qc=A*A-2*Q; double disc=qb*qb-4*qa*qc; double b;
    if(disc<0) b=a1*ru()*0.5; else { double r1=(-qb+sqrt(disc))/(2*qa), r2=(-qb-sqrt(disc))/(2*qa); b = (r1>0 && r1<=a2)? r1 : r2; if(!(b>0)||b>a2) b=a2*ru(); }
    ll bi=llround(b); double uu=ru(); ll del = uu<0.6? ri(-3,3) : (ll)llround(b*(ru()-0.5)*0.02);
    w.push_back(a1); w.push_back(a2);
    for(int j=0;j<k;j++){ ll x=bi+del+(ru()<0.3?ri(-1,1):0); w.push_back(max<ll>(0,min(x,a2))); }
    for(ll x:r) w.push_back(x);
    break; }
  case 4: { // perturbations of equality cases
    vector<ll> base; int c=ri(0,7);
    if(c<5) base=EQ[c]; else { ll K=ri(1,5); base=kk1(K,4*K); }
    ll K = ru()<0.3? 1 : (ru()<0.5? ri(2,20) : ri(21,100000));
    for(ll x:base) w.push_back(x*K);
    ll r = ru()<0.5? ri(0,2) : max<ll>(1, K/ri(10,1000));
    for(auto& x:w) if(ru()<0.7) x=max<ll>(0,x+ri(-r,r));
    double u=ru();
    if(u<0.25 && w.size()<(size_t)lmax){ int e=ri(1,3); for(int j=0;j<e && w.size()<(size_t)lmax;j++) w.push_back(ri(0,max<ll>(1,K*ri(1,3)))); }
    else if(u<0.35 && w.size()>3){ w.erase(w.begin()+ri(2,w.size()-1)); }
    else if(u<0.5 && w.size()<(size_t)lmax){ w.push_back(w[ri(2,w.size()-1)]); }
    break; }
  case 5: { // (K,K-d, c^m, extra) families incl. (K,K,1^{4K}) neighbours
    int m = L-2; ll c = ru()<0.6? 1 : ri(1,1000); ll K;
    if(ru()<0.5) K = c* max<ll>(1, (m + ri(-3,3))/4); else K = c*ri(1, 30);
    K=max<ll>(K,c); ll scale = ru()<0.5? 1 : ri(2,10000);
    ll a1=K*scale, a2 = max<ll>(c*scale, a1 - (ru()<0.5?0:ri(0,a1/4)));
    w.push_back(a1); w.push_back(a2); for(int i=0;i<m;i++) w.push_back(c*scale + (ru()<0.2? ri(-2,2):0));
    for(auto& x:w) if(x<0) x=0;
    break; }
  case 6: { // multiscale + repeated blocks
    ll B=(ll[]){3,10,30,100}[ri(0,3)]; double u=ru();
    if(u<0.5){ for(int i=0;i<L;i++){ int s=ri(0,2); ll p=1; for(int j=0;j<s;j++) p*=B; w.push_back(ri(1,9)*p);} }
    else { // repeated blocks: blocks (x,x,x) or (x,y) repeated
      while((int)w.size()<L){ int s=ri(0,2); ll p=1; for(int j=0;j<s;j++) p*=B; ll x=ri(1,9)*p; int rep=ri(1,4); for(int j=0;j<rep && (int)w.size()<L;j++) w.push_back(x); }
    }
    if(ru()<0.3) for(auto& x:w) x += ri(-1,1); for(auto& x:w) if(x<0) x=0;
    break; }
  case 9: { // v-targeted: units h=1; n big entries >1, m small entries <=1 with sum x^2 = v; heads solve h=1 exactly in reals
    for(int tries=0; tries<1000; tries++){
      int n=ri(0,2); if(L-2-n<1) L=3+n; int m=L-2-n; double v = ru()<0.9? ru()*12.0 : 12.0+ru()*8.0; if(v>m) v=m*ru();
      vector<double> x(m); double u=ru();
      if(u<0.35){ for(auto& e:x) e=sqrt(v/m); }
      else if(u<0.6){ double c1=ru(), c2=ru(); int k=ri(0,m); double s=0; for(int j=0;j<m;j++){ x[j]= j<k? c1: c2; s+=x[j]*x[j]; } if(s<=0) continue; for(auto&e:x) e*=sqrt(v/s); }
      else { double s=0; for(auto&e:x){ e=ru(); s+=e*e;} for(auto&e:x) e*=sqrt(v/s); }
      bool ok=true; for(double e:x) if(e>1.0) ok=false; if(!ok) continue;
      vector<double> y(n); for(auto& e:y) e = ru()<0.4? 1.0+logu(1e-5,1e-1) : 1.0+logu(1e-2,5.0);
      double B=v; double my=0; for(double e:y){ B+=e*e; my=max(my,e);} for(double e:x) my=max(my,e);
      double d = ru()<0.2? 0.0 : logu(1e-3,60.0);
      double sAB=(d*d+2*B-1)/2; double a2=(sAB-d)/2, a1=a2+d; if(!(a2>=my) || a2<=0) continue;
      double F = logu(1e3, 1e6)/max(1.0,a1); if(F<1) F=1; F = max(F, 50.0); // resolution in units of h
      w.push_back(llround(a1*F)); w.push_back(llround(a2*F)); for(double e:y) w.push_back(llround(e*F)); for(double e:x) w.push_back(llround(e*F));
      if(w[0] > 3000000000LL){ w.clear(); continue; }
      break; }
    break; }
  case 7: { ll M=ri(1,12); for(int i=0;i<L;i++) w.push_back(ri(0,M)); break; }
  }
  if(w.size()<3) while(w.size()<3) w.push_back(0);
  sort(w.begin(),w.end(),greater<ll>());
}

// ------------- statistics -------------
struct Key{ vector<ll> v; bool operator<(const Key& o) const { return v<o.v; } };
static ll gcdl(ll a,ll b){ while(b){ll t=a%b;a=b;b=t;} return a; }
static vector<ll> canon(vector<ll> w){ ll g=0; for(ll x:w) g=gcdl(g,x); vector<ll> c; for(ll x:w) if(x) c.push_back(g? x/g : x); sort(c.begin(),c.end(),greater<ll>()); return c; }
static const int LM=22;
// prob compare: cnt * 2^(LM-L), exact (fits in 64-bit: cnt<2^22, so < 2^44)
static inline ll pscore(ll cnt,int L){ return cnt<<(LM-L); }
static const ll EIGHTH = 1LL<<(LM-3);

static void prvec(FILE* f, const vector<ll>& w){ fprintf(f,"["); for(size_t i=0;i<w.size();i++) fprintf(f,"%s%lld",i?",":"",w[i]); fprintf(f,"]"); }

int main(int argc,char**argv){
  if(argc>=2 && !strcmp(argv[1],"check")){
    int L; while(scanf("%d",&L)==1){ vector<ll> w(L); for(int i=0;i<L;i++){ scanf("%lld",&w[i]); w[i]=llabs(w[i]); }
      sort(w.begin(),w.end(),greater<ll>());
      ll c=count_hits(w,nullptr); int nc; bool hp; double v; if(L>=3) classify(w,nc,hp,v); else {nc=-9;hp=false;v=0;}
      int ce = (L>=3 && hp)? central_nonempty(w) : -1;
      printf("%lld %d %d %d %d\n",c,L,nc,(int)hp,ce); }
    return 0; }
  if(argc<6){ fprintf(stderr,"usage\n"); return 1; }
  int G=atoi(argv[2]); ull seed=strtoull(argv[3],0,10); ll NACC=atoll(argv[4]); int lmax=atoi(argv[5]); if(lmax>LM) lmax=LM; int NSTEP = argc>6? atoi(argv[6]) : 400;
  rs = seed*0x2545F4914F6CDD1DULL + 12345;
  ll acc[3]={0,0,0}, rej_n3=0, rej_h0=0, gens=0; ll perL[3][LM+1]; memset(perL,0,sizeof perL);
  ll vb[3][22]; memset(vb,0,sizeof vb); // bins of 0.5 on [0,10), bin 20 = [10,inf)
  ll db[3][6]; memset(db,0,sizeof db); // d/a1 bins: 0, (0,.001], (.001,.01], (.01,.1], (.1,.5], >.5
  ll best[3]={-1,-1,-1}; vector<ll> argbest[3];
  ll eqhits[3]={0,0,0}; ll eqvb[3][21]; memset(eqvb,0,sizeof eqvb); double eqvmax[3]={-1,-1,-1}; vector<ll> eqvarg[3]; ll eq_central_empty=0, eq_central_nonempty=0; int eqex=0;
  ll bestCN[3]={-1,-1,-1}; vector<ll> argCN[3];
  ll over=0; map<Key,ll> top; ll topmin=-1; // canonical -> pscore
  vector<ll> w; double gap;
  auto record=[&](const vector<ll>& w, ll cnt, int nc, double v, FILE* out){
    int L=w.size(); ll ps=pscore(cnt,L); acc[nc]++; perL[nc][L]++;
    int bi = v>=10? 20 : (int)(v/0.5); if(bi>19&&v<10) bi=19; vb[nc][bi]++;
    double d=(double)(w[0]-w[1])/(double)w[0]; int di= d==0?0: d<=1e-3?1: d<=1e-2?2: d<=0.1?3: d<=0.5?4:5; db[nc][di]++;
    if(ps>best[nc]){ best[nc]=ps; argbest[nc]=w; }
    if(ps>bestCN[nc] && central_nonempty(w)){ bestCN[nc]=ps; argCN[nc]=w; }
    if(ps>EIGHTH){ over++; fprintf(out,"OVER1/8 cnt=%lld L=%d n=%d v=%.6f ",cnt,L,nc,v); prvec(out,w); fprintf(out,"\n"); fflush(out); }
    if(ps==EIGHTH){ eqhits[nc]++; eqvb[nc][bi]++; if(v>eqvmax[nc]){eqvmax[nc]=v; eqvarg[nc]=w;} int ce=central_nonempty(w); if(ce) eq_central_nonempty++; else eq_central_empty++;
      if(eqex<12){ eqex++; fprintf(out,"EQHIT n=%d v=%.6f central_nonempty=%d ",nc,v,ce); prvec(out,w); fprintf(out,"\n"); } }
    if(top.size()<20 || ps>=topmin){ Key k{canon(w)}; if(!top.count(k)){ top[k]=ps;
        if(top.size()>20){ auto mn=top.begin(); for(auto jt=top.begin();jt!=top.end();++jt) if(jt->second<mn->second) mn=jt; top.erase(mn);}
        topmin=(1LL<<62); for(auto& kv:top) topmin=min(topmin,kv.second); } }
  };
  FILE* out=stdout;
  if(G!=8 && G!=10){
    while(acc[0]+acc[1]+acc[2] < NACC){ gen(G,lmax,w); gens++;
      int nc; bool hp; double v; classify(w,nc,hp,v); if(!hp){rej_h0++; continue;} if(nc>=3){rej_n3++; continue;}
      ll cnt=count_hits(w,nullptr); record(w,cnt,nc,v,out); }
  } else {
    bool needCN = (G==10);
    // adversarial: restarts from generators 0..7, annealed hill-climb on (prob, -gap)
    ll evals=0; while(evals<NACC){
      int g0=ri(0,8); if(g0==8) g0=9; int nc; bool hp; double v;
      do{ gen(g0,lmax,w); gens++; classify(w,nc,hp,v);}while(!hp||nc>=3||(needCN&&!central_nonempty(w)));
      ll cnt=count_hits(w,&gap); evals++; record(w,cnt,nc,v,out);
      ll cur=pscore(cnt,w.size()); double cg=gap; double T=0.02;
      for(int step=0; step<NSTEP && evals<NACC; step++){
        vector<ll> x=w; int L=x.size(); double u=ru(); ll mx=x[0];
        if(u<0.5){ int i=ri(0,L-1); ll sc=max<ll>(1,(ll)(mx*logu(1e-6,0.05))); x[i]=max<ll>(0,x[i]+ri(-sc,sc)); }
        else if(u<0.6){ ll f=ri(2,10); for(auto& y:x) y=y*f+ri(-1,1); for(auto&y:x) if(y<0)y=0; }
        else if(u<0.7 && L<lmax){ x.push_back(ri(0,max<ll>(1,(ll)(mx*ru()*0.5)))); }
        else if(u<0.8 && L>3){ x.erase(x.begin()+ri(0,L-1)); }
        else if(u<0.9 && L<lmax){ x.push_back(x[ri(0,L-1)]); }
        else { int i=ri(0,L-1), j=ri(0,L-1); ll s=ri(1,max<ll>(1,mx/1000)); x[i]+=s; x[j]=max<ll>(0,x[j]-s); }
        if(x.size()<3) continue; if(x[0]>4000000000LL) continue; // keep overflow-safe
        sort(x.begin(),x.end(),greater<ll>()); ll z=0; for(ll y:x) z+=y; if(z==0) continue;
        classify(x,nc,hp,v); if(!hp||nc>=3) continue; if(needCN && !central_nonempty(x)) continue;
        double g2; ll c2=count_hits(x,&g2); evals++; record(x,c2,nc,v,out); ll p2=pscore(c2,x.size());
        bool accept = p2>cur || (p2==cur && (g2<=cg || ru()<exp(-(g2-cg)/T)));
        if(accept){ w=x; cur=p2; cg=g2; }
        T*= (NSTEP>400? 0.999 : 0.995);
      }
    }
  }
  ll tot=acc[0]+acc[1]+acc[2];
  printf("SUMMARY G=%d seed=%llu lmax=%d generated=%lld accepted=%lld rej_n>=3=%lld rej_h<=0=%lld\n",G,seed,lmax,gens,tot,rej_n3,rej_h0);
  for(int n=0;n<3;n++){ printf("n=%d count=%lld eqhits=%lld max=%lld/%lld ",n,acc[n],eqhits[n],best[n],1LL<<LM); if(best[n]>=0) prvec(stdout,argbest[n]); printf("\n");
    printf("  perL:"); for(int L=3;L<=LM;L++) printf(" %lld",perL[n][L]); printf("\n");
    printf("  vbins(0.5 wide,[10,inf) last):"); for(int b=0;b<21;b++) printf(" %lld",vb[n][b]); printf("\n");
    printf("  eq1/8 vbins:"); for(int b=0;b<21;b++) printf(" %lld",eqvb[n][b]); printf("  eq1/8 max v=%.6f ",eqvmax[n]); if(eqvmax[n]>=0) prvec(stdout,eqvarg[n]); printf("\n");
    printf("  dbins(0,1e-3,1e-2,.1,.5,>.5):"); for(int b=0;b<6;b++) printf(" %lld",db[n][b]); printf("\n"); }
  for(int n=0;n<3;n++){ printf("CN n=%d max_with_central_nonempty=%lld/%lld ",n,bestCN[n],1LL<<LM); if(bestCN[n]>=0) prvec(stdout,argCN[n]); printf("\n"); }
  printf("eq_central_empty=%lld eq_central_nonempty=%lld over1/8=%lld\n",eq_central_empty,eq_central_nonempty,over);
  vector<pair<ll,vector<ll>>> tv; for(auto& kv:top) tv.push_back({kv.second,kv.first.v}); sort(tv.begin(),tv.end(),[](auto&a,auto&b){return a.first>b.first;});
  for(auto& p:tv){ printf("TOP %lld/%lld ",p.first,1LL<<LM); prvec(stdout,p.second); printf("\n"); }
  return 0;
}
