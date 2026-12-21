// Round 6 (budget-parametrised copy of r5CV_cover.cpp): proves E[count - (1-eps)C] <= 0, eps = EN/ED.
// Worker CV: independent cover for n = 0 (no residual coefficient exceeds h), 1/4 <= v <= 10.
// Written from memos/external_round4.md lines 1-204 only.  All accept decisions exact (integers).
// Usage: r5CV_cover <first_root_v_index> <last_root_v_index_exclusive> <cert_out> [opts]
// Units: everything in mesh units 1/W (W = 256) of h; thresholds in units 1/(2W^2).
#include <bits/stdc++.h>
using namespace std;
typedef long long ll; typedef __int128 LL;
static const ll W = 256;
static ll D = 1000000;                // scale of H in the PL test (set from ED)
static ll EN = 0, ED = 1; static int USE_BB = 1; // budget (1 - EN/ED) C, counts scaled by ED
static const ll FMAX = 10000000000000LL; // soft ceiling for candidate F (any value is verified)
static int USE_CAPS = 0;              // group caps (Section 3.1) -- off by default
static int MAXM = 8;

struct Box { int vlo, vhi, dlo, dhi, ray, m, cap; int lo[12], hi[12]; };
struct Der { bool ok; int cap; int lo[12], hi[12]; ll Uw2, Unum; ll tau[4]; int c1; };

static ll fdiv(ll a, ll b) { ll q = a / b; if ((a % b != 0) && ((a < 0) != (b < 0))) q--; return q; }
static ll cdiv(ll a, ll b) { return -fdiv(-a, b); }
static ll isqrt_ceil(ll x) { if (x <= 0) return 0; ll r = (ll)sqrtl((long double)x); while (r * r > x) r--; while (r * r < x) r++; return r; }

Der derive(const Box& B) {
  Der d; d.ok = false; int m = B.m;
  ll bcap = LLONG_MAX;
  if (!B.ray) {
    ll num = 2 * W * B.vhi + (ll)(W - B.dlo) * (W - B.dlo) - 2 * W * W; // 4W * (b upper) in 1/W units
    if (num <= 0) return d;            // b <= 0 impossible (b >= r_1 > 0 since v > 0)
    bcap = cdiv(num, 4 * W);
  }
  ll prev = min<ll>(W, bcap);
  for (int k = 0; k < m; k++) { d.hi[k] = (int)min<ll>(B.hi[k], prev); prev = d.hi[k]; d.lo[k] = B.lo[k]; }
  ll cap = min<ll>(B.cap, prev);
  for (int k = m - 2; k >= 0; k--) d.lo[k] = max(d.lo[k], d.lo[k + 1]);
  for (int k = 0; k < m; k++) { if (d.lo[k] < 0) d.lo[k] = 0; if (d.lo[k] > d.hi[k]) return d; }
  if (!B.ray && m > 0 && d.lo[0] > bcap) return d;
  ll S = 0, Sh = 0; for (int k = 0; k < m; k++) { S += (ll)d.lo[k] * d.lo[k]; Sh += (ll)d.hi[k] * d.hi[k]; }
  ll Unum = W * B.vhi - S; if (Unum < 0) return d;
  cap = min<ll>(cap, isqrt_ceil(Unum));
  if (cap < 0) cap = 0;
  if (cap == 0 && W * B.vlo > Sh) return d;  // v = sum of peeled squares <= Sh
  d.cap = (int)cap; d.Unum = Unum; d.Uw2 = max<ll>(1, Unum);
  ll rm = m > 0 ? d.lo[0] : 0;
  ll t2, t3;
  if (!B.ray) {
    t2 = max(2 * W * W + 4 * W * rm, 2 * W * B.vlo + (ll)(W - B.dhi) * (W - B.dhi));
    t3 = max(t2 + 4 * W * B.dlo, 2 * W * B.vlo + (ll)(W + B.dlo) * (W + B.dlo));
  } else {
    t2 = max(2 * W * W + 4 * W * rm, 2 * W * B.vlo + W * W);
    t3 = max(t2 + 8 * W * W, 2 * W * B.vlo + 9 * W * W);
  }
  d.tau[0] = 2 * W * W; d.tau[1] = t2; d.tau[2] = t3; d.tau[3] = t2 + t3 - 2 * W * W;
  d.c1 = m > 0 ? d.hi[0] : (int)cap;
  d.ok = true; return d;
}

bool blackbox(const Box& B, const Der& d) {
  return B.vhi * 2 <= 7 * W && 10000LL * d.c1 * d.c1 <= 1156LL * W * B.vlo;
}

// Group membership (Section 3.1).  k: leader index, bit0 of k set = b negative, bit1 = a negative.
// mask bit j set = r_{j+1} positive.
bool ingroup(int m, int k, ll mask) {
  int an = (k >> 1) & 1, bn = k & 1; int rn = m - __builtin_popcountll(mask);
  if (m == 3) return !an && (bn + rn == 1);
  if (m == 4) { int first = an + bn + ((mask & 1) ? 0 : 1) + ((mask & 2) ? 0 : 1);
    int last = ((mask & 4) ? 0 : 1) + ((mask & 8) ? 0 : 1);
    return (first == 1 && last == 0) || (first == 0 && last == 2); }
  if (m == 6) return an + bn + rn == 2;
  if (m == 8) return !an && (bn + rn == 3);
  return false;
}
// H table (counts, not scaled) for cells i = 0..N-1, and H[N] = 3C.
void htable(const Box& B, const Der& d, int J, int N, vector<ll>& H) {
  int m = B.m; ll C = 1LL << m;
  vector<ll> plus(N + 2, 0), minusc(N + 2, 0);
  ll den = 2 * W * W;
  for (int k = 0; k < 4; k++) for (ll mask = 0; mask < C; mask++) {
    ll Sp = 0; for (int j = 0; j < m; j++) Sp += ((mask >> j) & 1) ? d.hi[j] : -d.lo[j];
    ll q = d.tau[k] - 2 * W * Sp;
    ll fl = fdiv((ll)J * q, den);
    ll a = max<ll>(0, fl); if (a < N) plus[a]++;           // wins at +|y| for i >= fl
    ll b = min<ll>(N - 1, -fl - 1); if (b >= 0) minusc[b]++; // wins at -|y| for i <= -fl-1
  }
  H.assign(N + 1, 0);
  ll run = 0; for (int i = 0; i < N; i++) { run += plus[i]; H[i] = run; }
  run = 0; for (int i = N - 1; i >= 0; i--) { run += minusc[i]; H[i] += run; }
  if (USE_CAPS && (m == 3 || m == 4 || m == 6 || m == 8)) {
    // recount: remove group patterns, add min(group count, cap)
    ll capv = m == 3 ? 5 : m == 4 ? 9 : m == 6 ? 42 : 112;
    vector<ll> gp(N + 2, 0), gm(N + 2, 0);
    for (int k = 0; k < 4; k++) for (ll mask = 0; mask < C; mask++) {
      if (!ingroup(m, k, mask)) continue;
      ll Sp = 0; for (int j = 0; j < m; j++) Sp += ((mask >> j) & 1) ? d.hi[j] : -d.lo[j];
      ll q = d.tau[k] - 2 * W * Sp;
      ll fl = fdiv((ll)J * q, den);
      ll a = max<ll>(0, fl); if (a < N) gp[a]++;
      ll b = min<ll>(N - 1, -fl - 1); if (b >= 0) gm[b]++;
    }
    vector<ll> g(N, 0);
    run = 0; for (int i = 0; i < N; i++) { run += gp[i]; g[i] = run; }
    run = 0; for (int i = N - 1; i >= 0; i--) { run += gm[i]; g[i] += run; }
    for (int i = 0; i < N; i++) H[i] = H[i] - g[i] + min(g[i], capv);
  }
  for (int i = 0; i < N; i++) H[i] = min(ED * H[i], ED * 4 * C) - (ED - EN) * C;
  H[N] = ED * 4 * C - (ED - EN) * C;
}

struct Params { int J, N, M; ll B; };
Params params(const Box& B, const Der& d, int J, int cap) {
  Params p; p.J = J; p.N = (B.vhi * 2 <= 7 * W) ? 6 * J : 16 * J;
  p.M = (int)cdiv(2LL * J * cap, W); if (p.M < 1) p.M = 1;
  p.B = cdiv(2LL * J * J * d.Uw2, W * W);
  return p;
}

// quadratic: find rational t = tn/td >= 0 with H_i <= t (2 i^2 - B)
bool quadtest(const vector<ll>& H, const Params& p, ll& tn, ll& td) {
  ll Ln = 0, Ld = 1; bool hasU = false; ll Un = 0, Ud = 1;
  for (int i = 0; i <= p.N; i++) {
    ll e = 2LL * i * i - p.B;
    if (e == 0) { if (H[i] > 0) return false; }
    else if (e > 0) { if ((LL)H[i] * Ld > (LL)Ln * e) { Ln = H[i]; Ld = e; } }
    else { if (H[i] > 0) return false; ll n = -H[i], dd = -e; if (!hasU || (LL)n * Ud < (LL)Un * dd) { Un = n; Ud = dd; hasU = true; } }
  }
  if (Ln < 0) { Ln = 0; Ld = 1; }
  if (hasU && (LL)Ln * Ud > (LL)Un * Ld) return false;
  tn = Ln; td = Ld; return true;
}

// PL verify (corner-pair formulation)
static inline ll Fo(const vector<ll>& F, int x) { return x >= 0 ? F[x] : -F[-x]; }
bool plverify(const vector<ll>& H, const Params& p, const vector<ll>& F, ll* ncheck) {
  int N = p.N, M = p.M; ll B = p.B;
  if (F[0] != 0) return false;
  for (int i = 1; i <= N; i++) if (F[i] < F[i - 1]) return false;
  vector<ll> G(N + 1);
  for (int i = 0; i <= N; i++) { G[i] = (ll)i * F[i] - H[i] * D; if (G[i] < 0) return false; }
  // g of signed cell j:
  auto g = [&](int j) { int a = max(j, -j - 1); return G[a]; };
  ll cnt = 0;
  for (int x = -N; x <= N; x++) for (int y = x + 1; y <= min(N, x + M); y++) {
    LL lhs = (LL)B * (Fo(F, y) - Fo(F, x));
    int cx[2] = {x - 1, x}, cy[2] = {y - 1, y};
    for (int a = 0; a < 2; a++) for (int b = 0; b < 2; b++) {
      int i = cx[a], j = cy[b];
      if (i < -N - 1 || i > N || j < -N - 1 || j > N || i > j || j - i > M) continue;
      cnt++;
      if (lhs > (LL)(y - x) * (g(i) + g(j))) return false;
    }
  }
  if (ncheck) *ncheck += cnt;
  return true;
}

// greedy candidate: process index n = 1..N, all tests whose max |corner| = n.
bool plbuild(const vector<ll>& H, const Params& p, int kn, int kd, vector<ll>& F) {
  int N = p.N, M = p.M; ll B = p.B;
  F.assign(N + 1, 0);
  vector<ll> G(N + 1, 0);
  G[0] = -H[0] * D; if (G[0] < 0) return false;
  for (int n = 1; n <= N; n++) {
    ll lo = max(F[n - 1], cdiv(H[n] * D, n)), up = LLONG_MAX;
    for (int x = -n; x <= n; x++) for (int y = x + 1; y <= min(n, x + M); y++) {
      if (max(abs(x), abs(y)) != n) continue;
      int cx[2] = {x - 1, x}, cy[2] = {y - 1, y};
      for (int a = 0; a < 2; a++) for (int b = 0; b < 2; b++) {
        int i = cx[a], j = cy[b];
        if (i < -N - 1 || i > N || j < -N - 1 || j > N || i > j || j - i > M) continue;
        // alpha*F_n + beta <= 0
        LL alpha = 0, beta = 0;
        auto addF = [&](int z, ll s) { // s * B * F(z)
          int az = abs(z); ll sg = z >= 0 ? 1 : -1;
          if (az == n) alpha += (LL)s * B * sg; else beta += (LL)s * B * sg * F[az]; };
        addF(y, 1); addF(x, -1);
        auto addG = [&](int c) { int ac = max(c, -c - 1);
          if (ac == n) { alpha -= (LL)(y - x) * n; beta += (LL)(y - x) * H[n] * D; }
          else beta -= (LL)(y - x) * G[ac]; };
        addG(i); addG(j);
        if (alpha == 0) { if (beta > 0) return false; }
        else if (alpha > 0) { LL v = -beta; ll ub = (ll)((v >= 0) ? v / alpha : -((-v + alpha - 1) / alpha)); up = min(up, ub); }
        else { LL v = beta, a2 = -alpha; ll lb = (ll)((v >= 0) ? (v + a2 - 1) / a2 : -((-v) / a2)); lo = max(lo, lb); }
      }
    }
    if (lo > up) return false;
    ll hi = min(up, max(lo, FMAX));
    ll val = lo + (ll)((LL)(hi - lo) * kn / kd);
    F[n] = val; G[n] = (ll)n * val - H[n] * D;
  }
  return true;
}

// ---------------------------------------------------------------- recursion
static FILE* OUT; static ll NEXTID = 0;
static ll cntP = 0, cntK = 0, cntQ = 0, cntL = 0, cntU = 0, cntS = 0, cntX = 0, corners = 0;

void writebox(const Box& B) {
  fprintf(OUT, " %d %d %d %d %d %d %d", B.vlo, B.vhi, B.dlo, B.dhi, B.ray, B.cap, B.m);
  for (int k = 0; k < B.m; k++) fprintf(OUT, " %d %d", B.lo[k], B.hi[k]);
}

// try leaf certificate with remaining-step cap `cap` (<= derived cap). Writes the leaf if ok.
bool tryleaf(const Box& B, const Der& d, ll id, ll parent, bool write) {
  static const int Js[3] = {8, 16, 32};
  vector<ll> H, F;
  for (int t = 0; t < 3; t++) {
    Params p = params(B, d, Js[t], d.cap); htable(B, d, Js[t], p.N, H);
    ll tn, td; if (quadtest(H, p, tn, td)) {
      if (write) { fprintf(OUT, "%lld %lld Q", id, parent); writebox(B); fprintf(OUT, " | %d %lld %lld\n", Js[t], tn, td); cntQ++; }
      return true; }
  }
  static const int kn[3] = {1, 1, 1}, kd[3] = {1, 2, 8};
  for (int t = 0; t < 3; t++) {
    Params p = params(B, d, Js[t], d.cap); htable(B, d, Js[t], p.N, H);
    if (H[0] > 0) continue;
    for (int k = 0; k < 3; k++) {
      if (!plbuild(H, p, kn[k], kd[k], F)) continue;
      ll c = 0; if (!plverify(H, p, F, &c)) continue;
      if (write) { corners += c; fprintf(OUT, "%lld %lld L", id, parent); writebox(B); fprintf(OUT, " | %d %lld %d", Js[t], D, p.N);
        for (int i = 1; i <= p.N; i++) fprintf(OUT, " %lld", F[i]); fprintf(OUT, "\n"); cntL++; }
      return true;
    }
  }
  return false;
}

void cover(Box B, ll parent, int depth);

void cover(Box B, ll parent, int depth) {
  ll id = NEXTID++;
  Der d = derive(B);
  if (!d.ok) { fprintf(OUT, "%lld %lld P", id, parent); writebox(B); fprintf(OUT, "\n"); cntP++; return; }
  if (USE_BB && blackbox(B, d)) { fprintf(OUT, "%lld %lld K", id, parent); writebox(B); fprintf(OUT, "\n"); cntK++; return; }
  if (tryleaf(B, d, id, parent, true)) return;
  int m = B.m;
  bool bis = (m >= MAXM) || (m >= 5 && d.cap < 72) || d.cap == 0;
  if (!bis) {
    // peel: try smaller caps
    int tsel = -1;
    for (int t = d.cap / 2; ; t /= 2) {
      Box C = B; C.cap = t; Der dc = derive(C);
      if (!dc.ok || (USE_BB && blackbox(C, dc)) || tryleaf(C, dc, 0, 0, false)) { tsel = t; break; }
      if (t == 0) break;
    }
    fprintf(OUT, "%lld %lld X", id, parent); writebox(B); fprintf(OUT, " | %d\n", tsel); cntX++;
    int start = 0;
    if (tsel >= 0) { Box C = B; C.cap = tsel; cover(C, id, depth + 1); start = tsel; }
    int top = d.cap;
    for (int l = start; l < top; l += 8) {
      int u = min(l + 8, top);
      Box C = B; C.m = m + 1; C.lo[m] = l; C.hi[m] = u; C.cap = u;
      cover(C, id, depth + 1);
      if (u >= top) break;
    }
    return;
  }
  // bisect the widest (weighted) interval
  int best = -1; ll bw = 0;
  if (B.vhi - B.vlo > bw) { bw = B.vhi - B.vlo; best = 100; }
  if (!B.ray && B.dhi - B.dlo > bw) { bw = B.dhi - B.dlo; best = 101; }
  for (int k = 0; k < m; k++) { ll w = 2LL * (d.hi[k] - d.lo[k]); if (w > bw) { bw = w; best = k; } }
  if (bw <= 1 || depth > 200) {
    fprintf(OUT, "%lld %lld U", id, parent); writebox(B); fprintf(OUT, "\n"); cntU++;
    fprintf(stderr, "UNRESOLVED"); for (int k = 0; k < 1; k++); fprintf(stderr, " v=[%d,%d] d=[%d,%d] ray=%d cap=%d m=%d", B.vlo, B.vhi, B.dlo, B.dhi, B.ray, B.cap, B.m);
    for (int k = 0; k < m; k++) fprintf(stderr, " [%d,%d]", B.lo[k], B.hi[k]); fprintf(stderr, "\n");
    return;
  }
  Box c1 = B, c2 = B; int mid;
  if (best == 100) { mid = (B.vlo + B.vhi) / 2; c1.vhi = mid; c2.vlo = mid; }
  else if (best == 101) { mid = (B.dlo + B.dhi) / 2; c1.dhi = mid; c2.dlo = mid; }
  else { int lo = d.lo[best], hi = d.hi[best]; mid = (lo + hi) / 2; c1.lo[best] = lo; c1.hi[best] = mid; c2.lo[best] = mid; c2.hi[best] = hi; }
  fprintf(OUT, "%lld %lld S", id, parent); writebox(B); fprintf(OUT, " | %d %d\n", best, mid); cntS++;
  cover(c1, id, depth + 1); cover(c2, id, depth + 1);
}

int main(int argc, char** argv) {
  if (argc < 4) { fprintf(stderr, "usage\n"); return 1; }
  int a = atoi(argv[1]), b = atoi(argv[2]); OUT = fopen(argv[3], "w");
  if (argc > 4) NEXTID = atoll(argv[4]);
  if (argc > 5) USE_CAPS = atoi(argv[5]);
  if (argc > 7) { EN = atoll(argv[6]); ED = atoll(argv[7]); }
  if (argc > 8) USE_BB = atoi(argv[8]);
  if (EN < 0 || ED <= 0 || EN >= ED) { fprintf(stderr, "bad eps\n"); return 1; }
  D = max<ll>(1, 1000000 / ED);
  fprintf(stderr, "budget eps=%lld/%lld D=%lld blackbox=%d caps=%d\n", EN, ED, D, USE_BB, USE_CAPS);
  // root boxes: v in [64+16k, 80+16k], k = 0..155 ; d in [16j,16j+16], j=0..15, plus ray
  for (int k = a; k < b; k++) {
    for (int j = 0; j <= 16; j++) {
      Box B; memset(&B, 0, sizeof B); B.vlo = 64 + 16 * k; B.vhi = B.vlo + 16; B.m = 0; B.cap = W;
      if (j < 16) { B.ray = 0; B.dlo = 16 * j; B.dhi = 16 * j + 16; } else { B.ray = 1; B.dlo = 2 * W; B.dhi = 2 * W; }
      fprintf(OUT, "R %d %d\n", k, j);
      cover(B, -1, 0);
    }
    fprintf(stderr, "k=%d nodes=%lld P=%lld K=%lld Q=%lld L=%lld X=%lld S=%lld U=%lld corners=%lld\n", k, NEXTID, cntP, cntK, cntQ, cntL, cntX, cntS, cntU, corners);
  }
  fclose(OUT);
  printf("TOTAL nodes=%lld pruned=%lld blackbox=%lld quad=%lld pl=%lld peel=%lld bisect=%lld unresolved=%lld corners=%lld\n", NEXTID, cntP, cntK, cntQ, cntL, cntX, cntS, cntU, corners);
  return 0;
}
