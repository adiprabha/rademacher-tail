// n = 0, 1/4 <= v <= 10. C++17. All certificate tests are integer tests.
// Compile e.g. c++ -std=c++17 -O3 zero.cpp -o zero
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
using namespace std;
using I = long long;
constexpr int W = 256, L = 512;
constexpr I D = 100000000;
static_assert(numeric_limits<I>::digits >= 63 && numeric_limits<int>::digits >= 31);
using Row = array<I,L+1>;
struct Range { int l,u; };                  // closed, in units of 1/W
struct Box { Range v,d; vector<Range> r; }; // d = [2W,2W] encodes [2,infinity)
struct Bounds { int cap,V; array<int,4> T; };
I calls=0, pruned=0, fourier=0, moment=0, linear=0, corners=0;
I depth[9]={};
// ---- R4-G1a instrumentation (output only; no change of control flow) ----
#include <cstdio>
FILE* dumpf=nullptr;
I next_id=0;
int cJ=0,cN=0,cM=0,cz=0; I cB=0,ct=0; int ckind=0;   // last accepted certificate (1 quadratic, 2 linear)
Row cF{}, cH{};
I lin_by_m[9]={}, quad_by_m[9]={};
int SAMPLE_L=41, SAMPLE_Q=1;
int MUT=0; I mut_total=0, mut_pass=0; int cmut[3]={0,0,0}; I mut_pass_kind[3]={0,0,0};   // R4-G1a mutation switches (0 = none)
// -------------------------------------------------------------------------
void require(bool b) { if(!b) throw runtime_error("certificate failure"); }
int sq(int x) { return x*x; }
int ceilroot(int n) {
    int lo=0, hi=1024;
    require(n>0 && sq(hi)>=n);
    while (lo+1<hi) { int q=(lo+hi)/2; if(sq(q)<n) lo=q; else hi=q; }
    return hi;
}
int bits(int x) { int n=0; for(;x;x>>=1) n+=x&1; return n; }

// Compute bounds on the remaining step and variance, and on all thresholds.
// V has denominator W^2. Each T entry has denominator 2 W^2.
Bounds bounds(const Box& a) {
    int d=a.d.l, e=a.d.u, z=max({0,W-e,d-W}), p=max(abs(d-W),abs(e-W));
    int V=a.v.u*W;
    int cap = d==2*W ? W : min(W,(2*V+sq(p)-2*W*W)/(4*W)+1);
    int c=0;
    for(auto r:a.r) {
        if(r.l>cap) return {};
        cap=min(cap,r.u);
        V-=sq(r.l);
        c=max(c,r.l);
    }
    if(V<0 || cap<=0) return {};
    V=max(1,V);
    int t=max(2*a.v.l*W+sq(z),2*(W+2*c)*W);
    int u=max(t+4*d*W,2*a.v.l*W+sq(W+d));
    return {min(cap,ceilroot(V)),V,{2*W*W,t,u,t+u-2*W*W}};
}

// The bit for a peeled step is 1 for a positive sign.
// b has bit 0 for flipping the second leader, bit 1 for flipping the first.
bool grouped(int m,int mask,int b) {
    int k=m-bits(mask)+bits(b);
    if(m==3) return k==1 && b!=2;
    if(m==4) return (k==1 && (mask&12)==12) || (mask==3 && b==0);
    if(m==6) return k==2;
    if(m==8) return k==3 && b<2;
    return false;
}
Row scores(const Box& a,const Bounds& P,int J,int N) {
    int m=int(a.r.size()), C=1<<m;
    Row H{}, A{};
    H[0]=-C*D;
    for(int mask=0;mask<C;mask++) {
        int hi=0;
        for(int i=0;i<m;i++)
            hi+=((mask>>i)&1) ? a.r[i].u : -a.r[i].l;
        for(int b=0;b<4;b++) {
            Row& row=grouped(m,mask,b)?A:H;
            const I E=2*W*W, t=I(J)*(P.T[b]-2*W*hi);
            // Difference arrays for the two possible wins in cell i.
            // For +y add D where E*(i+1)>t. For -y add D where -E*i>t.
            I first=max(0LL,t/E);
            if(first<N) row[first]+=D;
            if(t<0) {
                I end=(-t+E-1)/E;
                row[0]+=D;
                if(end<N) row[end]-=D;
            }
        }
    }
    int limit=(m==3?5:m==4?9:m==6?42:m==8?112:0);
    if(MUT==4) limit=1<<20;                                    // no joint caps (weaker, still valid)
    if(MUT==5) limit=(m==3?3:m==4?7:m==6?41:m==8?111:0);       // INVALID smaller caps
    if(MUT==6) limit=(m==6?41:limit);                          // INVALID: only 42 -> 41
    for(int i=1;i<N;i++) { H[i]+=H[i-1]; A[i]+=A[i-1]; }
    for(int i=0;i<N;i++) H[i]+=min(A[i],limit*D);
    H[N]=3*C*D;
    return H;
}

// No reliance on the construction of F. Verify the inequality on both
// endpoints of every pair of signed cells, including the two exterior rays.
bool verify(int N,int M,I B,const Row& H,const Row& F) {
    Row G{};
    if(F[0]!=0) return false;
    for(int i=0;i<=N;i++) {
        if(i && F[i]<F[i-1]) return false;
        G[i]=i*F[i]-H[i];
        if(G[i]<0) return false;
    }
    auto f=[&](int a) { return a<0 ? -F[-a] : F[a]; };
    auto g=[&](int i) { return G[i<0 ? -i-1 : i]; };
    I count=0;
    for(int i=-N-1;i<=N;i++)
        for(int j=max(i,-N);j<=min(i+M,N);j++) {
            I rhs=g(i)+g(j);
            for(int x=max(-N,i);x<=min(i+1,N);x++)
                for(int y=j;y<=min(j+1,N);y++)
                    if(x<y && y-x<=M) {
                        if(B*(f(y)-f(x))>(y-x)*rhs) return false;
                        count++;
                    }
        }
    corners+=count;
    return true;
}

// Search only. A failed attempt is never used as evidence.
bool candidate(int N,int M,I B,const Row& H,int param) {
    Row F{},G{};
    G[0]=-H[0];
    for(int j=1;j<=N;j++) F[j]=100*D;
    for(int pass=0;pass<6;pass++) {
        bool changed=false;
        for(int j=1;j<=N;j++) {
            I u=F[j];
            for(int i=max(j-M,1-j);i<j;i++) {
                int k=abs(i), l=j-i;
                I p=k?min(G[k],G[k-1]):G[0], y=i<0?-F[k]:F[k];
                u=min(u,y+l*(p+G[j-1])/B);
                if(l==M) p=i<0?G[k-1]:G[k];
                I den=B-l*j;
                if(den>0) u=min(u,(B*y+l*(p-H[j]))/den);
            }
            if(2*j<=M) {
                u=min(u,2*j*G[j-1]/B);
                if(2*j<M && B>2*j*j) u=min(u,-2*j*H[j]/(B-2*j*j));
                if(2*j==M && B>j*j) u=min(u,j*(G[j-1]-H[j])/(B-j*j));
                if(param) u=min(u,-H[0]*j*param/(4*B));
            }
            if(u<0 || j*u<H[j]) return false;
            F[j]=u; G[j]=j*u-H[j];
            for(int i=j-1;i>0 && F[i]>u;i--) {
                F[i]=u; G[i]=i*u-H[i];
                if(G[i]<0) return false;
                changed=true;
            }
        }
        if(!changed) break;
    }
    if(MUT==1) F[(N+1)/2]+=D;                                  // corrupt one certificate value before the gate
    if(MUT==2) for(int j=(N+1)/2;j<=N;j++) F[j]+=D/10;         // shift the upper half (stays monotone)
    bool okv=verify(N,M,B,H,F);
    if(MUT==3 && okv) {                                        // kill-rate of single-value corruptions, flow unchanged
        I c0=corners;
        for(int kind=0;kind<3;kind++) {
            Row F2=F; Row H2=H;
            if(kind==0) F2[(N+1)/2]+=D;
            if(kind==1) for(int j=(N+1)/2;j<=N;j++) F2[j]+=D/10;
            if(kind==2) H2[N/4]+=D;                            // one more possible win in one cell
            mut_total++; cmut[kind]=verify(N,M,B,H2,F2)?1:0; mut_pass+=cmut[kind]; mut_pass_kind[kind]+=cmut[kind];
        }
        corners=c0;
    }
    if(okv) cF=F;
    return okv;
}
bool prove(const Box& a,const Bounds& P,int cap) {
    require(cap>0 && cap<=P.cap);
    for(int J:{8,16,32}) {
        int N=(a.v.u>896 ? 16 : 6)*J, M=(2*cap*J+W-1)/W;
        I B=(2LL*P.V*J*J+W*W-1)/(W*W);
        require(N<=L && M>0 && M<=64 && B>0 && B<=20480);
        Row H=scores(a,P,J,N);
        if(H[0]>=0) continue;
        I t=0;
        for(int i=1;i<=N;i++) if(H[i]>0) {
            I den=2*i*i-B;
            if(den<=0) { t=-1; break; }
            t=max(t,(H[i]+den-1)/den);
        }
        if(t>=0) {
            bool ok=true;
            for(int i=0;i<=N;i++) if(H[i]>t*(2*i*i-B)) ok=false;
            if(ok) { moment++; ckind=1; cJ=J; cN=N; cM=M; cB=B; ct=t; cH=H; return true; }
        }
        for(int z:{0,5,3,7,2,4,6,1})
            if(candidate(N,M,B,H,z)) { linear++; ckind=2; cJ=J; cN=N; cM=M; cB=B; cz=z; cH=H; return true; }
    }
    return false;
}
void dumpcert(I id,const Box& a,int cap) {
    int m=int(a.r.size());
    if(ckind==1) {
        fprintf(dumpf,"Q %lld %d %d %d %d %lld %lld\n",id,cap,cJ,cN,cM,cB,ct);
        quad_by_m[m]++;
    } else {
        fprintf(dumpf,"L %lld %d %d %d %d %lld %d\n",id,cap,cJ,cN,cM,cB,cz);
        bool s = (lin_by_m[m]<40) || (linear%SAMPLE_L==0);
        lin_by_m[m]++;
        if(s) {
            fprintf(dumpf,"F %lld",id); for(int i=0;i<=cN;i++) fprintf(dumpf," %lld",cF[i]); fprintf(dumpf,"\n");
            fprintf(dumpf,"H %lld",id); for(int i=0;i<=cN;i++) fprintf(dumpf," %lld",cH[i]); fprintf(dumpf,"\n");
            if(MUT==3) fprintf(dumpf,"M %lld %d %d %d\n",id,cmut[0],cmut[1],cmut[2]);
        }
    }
}
void cover(Box a,I parent=-1) {
    calls++;
    I id=next_id++;
    int m=int(a.r.size());
    require(m<=8);
    depth[m]++;
    fprintf(dumpf,"N %lld %lld %d %d %d %d %d",id,parent,m,a.v.l,a.v.u,a.d.l,a.d.u);
    for(auto r:a.r) fprintf(dumpf," %d %d",r.l,r.u);
    fprintf(dumpf,"\n");
    // Sort bounds using the known weak ordering, without sorting any signs.
    for(int i=m-2;i>=0;i--) a.r[i].l=max(a.r[i].l,a.r[i+1].l);
    for(int i=0;i<m;i++) {
        if(i) a.r[i].u=min(a.r[i].u,a.r[i-1].u);
        if(a.r[i].l>a.r[i].u) { pruned++; fprintf(dumpf,"P %lld 1\n",id); return; }
    }
    Bounds P=bounds(a);
    if(!P.cap) { pruned++; fprintf(dumpf,"P %lld 2\n",id); return; }
    fprintf(dumpf,"X %lld %d %d %d %d %d %d\n",id,P.cap,P.V,P.T[0],P.T[1],P.T[2],P.T[3]);
    int c=m?a.r[0].u:P.cap;
    if(a.v.u<=896 && 10000LL*sq(c)<=1156LL*a.v.l*W) { fourier++; fprintf(dumpf,"C %lld %d\n",id,c); return; }
    if(prove(a,P,P.cap)) { dumpcert(id,a,P.cap); fprintf(dumpf,"A %lld\n",id); return; }
    if(m==8 || (m>=5 && P.cap<72)) {
        Range* q=&a.v;
        int w=q->u-q->l;
        if(a.d.l<2*W && a.d.u-a.d.l>w) { q=&a.d; w=q->u-q->l; }
        for(auto& r:a.r)
            if(2*(r.u-r.l)>w) { q=&r; w=2*(r.u-r.l); }
        require(w>4);
        int u=q->u, t=(q->l+u)/2;
        fprintf(dumpf,"B %lld %d %d\n",id,(q==&a.v)?-2:(q==&a.d)?-1:int(q-&a.r[0]),t);
        q->u=t; cover(a,id);
        q->u=u; q->l=t; cover(a,id);
        return;
    }
    int t=0;
    for(int c=P.cap/2;c>0;c/=2)
        if(prove(a,P,c)) { t=c; dumpcert(id,a,c); break; }
    // If t=0 the last interval includes zero, so an empty sum is covered.
    fprintf(dumpf,"S %lld %d %d\n",id,t,P.cap);
    for(int i=P.cap;i>t;) {
        Box b=a;
        int p=max(t,i-8);
        b.r.push_back({p,i});
        cover(b,id);
        i=p;
    }
}
int main(int argc,char** argv) {
    dumpf=fopen(argc>1?argv[1]:"/dev/null","w");
    if(argc>2) SAMPLE_L=atoi(argv[2]);
    if(argc>3) MUT=atoi(argv[3]);
    for(int i=64;i<2560;i+=16)
        for(int d=0;d<=W;d+=16)
            cover({{i,i+16},d==W?Range{2*W,2*W}:Range{d,d+16},{}});
    cout<<"n=0 OK. Boxes visited "<<calls<<", pruned "<<pruned
        <<", conditional "<<fourier<<", quadratic "<<moment
        <<", piecewise linear "<<linear<<", corners "<<corners<<"\nVisits by depth";
    for(auto n:depth) cout<<" "<<n;
    cout<<"\n";
    cout<<"quadratic by m"; for(auto n:quad_by_m) cout<<" "<<n;
    cout<<"\nlinear by m"; for(auto n:lin_by_m) cout<<" "<<n; cout<<"\n";
    if(MUT==3) cout<<"mutation kill test: corrupted (F or H) variants tried "<<mut_total<<", still accepted by verify "<<mut_pass<<" (by kind: F one value +D: "<<mut_pass_kind[0]<<", F upper half +D/10: "<<mut_pass_kind[1]<<", H one cell +D: "<<mut_pass_kind[2]<<")\n";
    fclose(dumpf);
}

