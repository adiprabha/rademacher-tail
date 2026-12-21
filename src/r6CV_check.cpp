// Round 6 budget copy: usage r6CV_check EN ED cert1 [cert2 ...]; certifies four-tail sum <= 1 - EN/ED.
// Worker CV: independent checker for the n = 0 cover certificate written by r5CV_cover.
// Re-derives every bound from the box alone, re-counts H per cell directly (sorted thresholds, no
// difference arrays), checks the quadratic multiplier and all signed-cell corner tests (cell-pair
// formulation), black-box and pruning conditions, and exhaustiveness of the tree.
// Usage: r5CV_check cert1 [cert2 ...]
#include <bits/stdc++.h>
using namespace std;
typedef long long ll; typedef __int128 LL;
static const ll W = 256;
static ll EN = 0, ED = 1;

struct Box { int vlo, vhi, dlo, dhi, ray, cap, m; int lo[12], hi[12]; };
struct Node { ll id, parent; char kind; Box b; ll e1, e2; };
static void die(const string& s) { printf("REJECT: %s\n", s.c_str()); exit(2); }

static ll floordiv(ll a, ll b) { ll q = a / b, r = a % b; if (r && ((r < 0) != (b < 0))) q--; return q; }
static ll ceildiv(ll a, ll b) { return -floordiv(-a, b); }
static ll csqrt(ll x) { ll r = 0; if (x <= 0) return 0; r = (ll)floor(sqrt((double)x)); while (r * r < x) r++; while (r > 0 && (r - 1) * (r - 1) >= x) r--; return r; }

// Sound tightening; returns false iff the box contains no admissible configuration (proved infeasible).
struct Dv { int cap; int lo[12], hi[12]; ll U; ll t[4]; int c1; };
bool derive(const Box& B, Dv& o) {
  int m = B.m;
  if (m < 0 || m > 11) die("bad m");
  ll ub = W;
  if (!B.ray) {
    if (B.dlo < 0 || B.dhi > W || B.dlo > B.dhi) die("bad d interval");
    // 4W * (W*b_max) = 2W*vhi + (W-dlo)^2 - 2W^2
    ll num = 2 * W * B.vhi + (W - B.dlo) * (W - B.dlo) - 2 * W * W;
    if (num <= 0) return false;
    ub = min(ub, ceildiv(num, 4 * W));
  } else if (B.dlo != 2 * W) die("ray must start at d=2");
  for (int k = 0; k < m; k++) { o.hi[k] = (int)min<ll>(B.hi[k], ub); ub = o.hi[k]; }
  o.cap = (int)min<ll>(B.cap, ub);
  for (int k = m - 1; k >= 0; k--) { o.lo[k] = max(0, B.lo[k]); if (k + 1 < m) o.lo[k] = max(o.lo[k], o.lo[k + 1]); }
  for (int k = 0; k < m; k++) if (o.lo[k] > o.hi[k]) return false;
  ll s = 0, sh = 0; for (int k = 0; k < m; k++) { s += (ll)o.lo[k] * o.lo[k]; sh += (ll)o.hi[k] * o.hi[k]; }
  ll Un = W * B.vhi - s; if (Un < 0) return false;
  o.cap = (int)min<ll>(o.cap, csqrt(Un)); if (o.cap < 0) o.cap = 0;
  if (o.cap == 0 && W * B.vlo > sh) return false;
  o.U = Un < 1 ? 1 : Un;
  ll rmax = m ? o.lo[0] : 0, W2 = W * W;
  ll t2 = 2 * W2 + 4 * W * rmax, t3;
  if (!B.ray) {
    t2 = max(t2, 2 * W * B.vlo + (W - B.dhi) * (W - B.dhi));
    t3 = max(t2 + 4 * W * B.dlo, 2 * W * B.vlo + (W + B.dlo) * (W + B.dlo));
  } else { t2 = max(t2, 2 * W * B.vlo + W2); t3 = max(t2 + 8 * W2, 2 * W * B.vlo + 9 * W2); }
  o.t[0] = 2 * W2; o.t[1] = t2; o.t[2] = t3; o.t[3] = t2 + t3 - 2 * W2;
  o.c1 = m ? o.hi[0] : o.cap; return true;
}

// group caps of Section 3.1, written from the definitions (positions listed explicitly)
static int groupcap(int m) { return m == 3 ? 5 : m == 4 ? 9 : m == 6 ? 42 : m == 8 ? 112 : -1; }
static bool grp(int m, int lead, ll mask) {
  // sign vector over positions 0=a,1=b,2..m+1 = r_1..r_m ; true = minus
  vector<int> neg(m + 2); neg[0] = (lead >> 1) & 1; neg[1] = lead & 1;
  for (int j = 0; j < m; j++) neg[2 + j] = !((mask >> j) & 1);
  int tot = 0; for (int x : neg) tot += x;
  if (m == 3) return neg[0] == 0 && tot == 1;
  if (m == 4) { if (tot == 1 && neg[0] + neg[1] + neg[2] + neg[3] == 1) return true; return tot == 2 && neg[4] && neg[5]; }
  if (m == 6) return tot == 2;
  if (m == 8) return neg[0] == 0 && tot == 3;
  return false;
}

// H_i for i=0..N-1 by direct counting; H_N = 3C.
static vector<ll> Hcells(const Box& B, const Dv& o, int J, int N) {
  int m = B.m; ll C = 1LL << m; ll W2x2 = 2 * W * W; int gc = groupcap(m);
  vector<ll> qa, qg;  // J*q for non-group / group patterns
  for (int L = 0; L < 4; L++) for (ll mask = 0; mask < C; mask++) {
    ll S = 0; for (int j = 0; j < m; j++) S += ((mask >> j) & 1) ? o.hi[j] : -(ll)o.lo[j];
    ll jq = (ll)J * (o.t[L] - 2 * W * S);
    if (gc > 0 && grp(m, L, mask)) qg.push_back(jq); else qa.push_back(jq);
  }
  sort(qa.begin(), qa.end()); sort(qg.begin(), qg.end());
  auto wins = [&](const vector<ll>& q, ll i) {
    // #{q < (i+1)*2W^2} + #{q < -i*2W^2}
    ll a = lower_bound(q.begin(), q.end(), (i + 1) * W2x2) - q.begin();
    ll b = lower_bound(q.begin(), q.end(), -i * W2x2) - q.begin();
    return a + b; };
  vector<ll> H(N + 1);
  for (int i = 0; i < N; i++) {
    ll w = wins(qa, i); ll g = wins(qg, i); if (gc > 0) g = min<ll>(g, gc);
    // budget: ED*(count) - (ED-EN)*C, count <= 4C always
    H[i] = min(ED * (w + g), ED * 4 * C) - (ED - EN) * C;
  }
  H[N] = ED * 4 * C - (ED - EN) * C; return H;
}

static ll nQ = 0, nL = 0, nK = 0, nP = 0, nU = 0, nX = 0, nS = 0, ncorner = 0;

static void leafparams(const Box& B, const Dv& o, int J, int& N, int& M, ll& Bv) {
  N = (2 * B.vhi <= 7 * W) ? 6 * J : 16 * J;
  M = (int)ceildiv(2LL * J * o.cap, W); if (M < 1) M = 1;
  Bv = ceildiv(2LL * J * J * o.U, W * W);
}

static void checkQ(const Box& B, int J, ll tn, ll td) {
  Dv o; if (!derive(B, o)) die("Q leaf on infeasible box (harmless but unexpected)");
  if (J != 8 && J != 16 && J != 32) die("bad J");
  if (tn < 0 || td <= 0) die("bad t");
  int N, M; ll Bv; leafparams(B, o, J, N, M, Bv);
  vector<ll> H = Hcells(B, o, J, N);
  for (int i = 0; i <= N; i++) if ((LL)H[i] * td > (LL)tn * (2LL * i * i - Bv)) die("quadratic test fails");
}

static void checkL(const Box& B, int J, ll Dsc, int Nrec, const vector<ll>& Fp) {
  Dv o; if (!derive(B, o)) die("L leaf on infeasible box");
  if (J != 8 && J != 16 && J != 32) die("bad J");
  if (Dsc <= 0) die("bad D");
  int N, M; ll Bv; leafparams(B, o, J, N, M, Bv);
  if (N != Nrec || (int)Fp.size() != N) die("N mismatch");
  vector<ll> F(N + 1); F[0] = 0; for (int i = 1; i <= N; i++) F[i] = Fp[i - 1];
  for (int i = 0; i < N; i++) if (F[i + 1] < F[i]) die("F not nondecreasing");
  vector<ll> H = Hcells(B, o, J, N);
  vector<LL> G(N + 1);
  for (int i = 0; i <= N; i++) { G[i] = (LL)i * F[i] - (LL)H[i] * Dsc; if (G[i] < 0) die("G negative"); }
  auto gs = [&](int j) -> LL { return j >= 0 ? G[j] : G[-j - 1]; };
  auto Fs = [&](int x) -> LL { return x >= 0 ? (LL)F[x] : -(LL)F[-x]; };
  for (int i = -N - 1; i <= N; i++) for (int j = i; j <= N && j <= i + M; j++) {
    LL gsum = gs(i) + gs(j);
    for (int x = i; x <= i + 1; x++) { if (x < -N || x > N) continue;
      for (int y = j; y <= j + 1; y++) { if (y < -N || y > N) continue;
        int sep = y - x; if (sep <= 0 || sep > M) continue;
        ncorner++;
        if ((LL)Bv * (Fs(y) - Fs(x)) > (LL)sep * gsum) die("corner test fails");
      } }
  }
}

int main(int argc, char** argv) {
  if (argc < 4) die("usage: EN ED certs...");
  EN = atoll(argv[1]); ED = atoll(argv[2]); if (EN < 0 || ED <= 0 || EN >= ED) die("bad eps");
  printf("budget eps = %lld/%lld\n", EN, ED);
  vector<Node> nodes; nodes.reserve(1 << 20);
  set<pair<int, int>> roots; vector<ll> rootids;
  for (int fi = 3; fi < argc; fi++) {
    FILE* f = fopen(argv[fi], "r"); if (!f) die("cannot open");
    char tok[64]; int pendingRoot = 0; int rk = 0, rj = 0;
    while (fscanf(f, "%63s", tok) == 1) {
      if (!strcmp(tok, "R")) { if (fscanf(f, "%d %d", &rk, &rj) != 2) die("parse R"); pendingRoot = 1; continue; }
      Node n; n.id = atoll(tok); char k[8];
      if (fscanf(f, "%lld %7s", &n.parent, k) != 2) die("parse");
      n.kind = k[0]; Box& b = n.b; memset(&b, 0, sizeof b);
      if (fscanf(f, "%d %d %d %d %d %d %d", &b.vlo, &b.vhi, &b.dlo, &b.dhi, &b.ray, &b.cap, &b.m) != 7) die("parse box");
      if (b.m < 0 || b.m > 11) die("m");
      for (int j = 0; j < b.m; j++) if (fscanf(f, "%d %d", &b.lo[j], &b.hi[j]) != 2) die("parse lohi");
      n.e1 = n.e2 = 0;
      if (pendingRoot) {
        if (n.parent != -1) die("root with parent");
        if (rk < 0 || rk > 155 || rj < 0 || rj > 16) die("root index");
        Box e; memset(&e, 0, sizeof e); e.vlo = 64 + 16 * rk; e.vhi = e.vlo + 16; e.cap = W; e.m = 0;
        if (rj < 16) { e.dlo = 16 * rj; e.dhi = 16 * rj + 16; } else { e.ray = 1; e.dlo = e.dhi = 2 * W; }
        if (memcmp(&e, &b, sizeof e)) die("root box mismatch");
        if (!roots.insert({rk, rj}).second) die("duplicate root");
        pendingRoot = 0;
      } else if (n.parent < 0) die("non-root without parent");
      char c = n.kind; char bar[4];
      if (c == 'P') { Dv o; if (derive(b, o)) die("pruned box not infeasible"); nP++; }
      else if (c == 'K') { Dv o; if (!derive(b, o)) die("K infeasible");
        if (!(2 * b.vhi <= 7 * W && 10000LL * o.c1 * o.c1 <= 1156LL * W * b.vlo)) die("black-box condition fails");
        // quoted certified bound on black-box domains: four-tail sum <= 999996059169648829/10^18 (worse of the two)
        { LL E18 = (LL)1000000000000000000LL; if ((LL)EN * E18 > (LL)ED * (E18 - (LL)999996059169648829LL)) die("eps exceeds black-box margin"); }
        nK++; }
      else if (c == 'Q') { int J; ll tn, td; if (fscanf(f, "%3s %d %lld %lld", bar, &J, &tn, &td) != 4) die("parse Q"); checkQ(b, J, tn, td); nQ++; }
      else if (c == 'L') { int J, N; ll Dsc; if (fscanf(f, "%3s %d %lld %d", bar, &J, &Dsc, &N) != 4) die("parse L");
        if (N <= 0 || N > 4096) die("N"); vector<ll> F(N); for (int i = 0; i < N; i++) if (fscanf(f, "%lld", &F[i]) != 1) die("parse F");
        checkL(b, J, Dsc, N, F); nL++; }
      else if (c == 'X') { if (fscanf(f, "%3s %lld", bar, &n.e1) != 2) die("parse X"); nX++; }
      else if (c == 'S') { if (fscanf(f, "%3s %lld %lld", bar, &n.e1, &n.e2) != 3) die("parse S"); nS++; }
      else if (c == 'U') { nU++; }
      else die("unknown kind");
      if (n.parent == -1) rootids.push_back(n.id);
      nodes.push_back(n);
    }
    fclose(f);
  }
  if (roots.size() != 156 * 17) die("missing roots");
  // structure
  unordered_map<ll, int> idx; idx.reserve(nodes.size() * 2);
  for (int i = 0; i < (int)nodes.size(); i++) if (!idx.emplace(nodes[i].id, i).second) die("duplicate id");
  vector<vector<int>> ch(nodes.size());
  for (int i = 0; i < (int)nodes.size(); i++) if (nodes[i].parent >= 0) {
    auto it = idx.find(nodes[i].parent); if (it == idx.end()) die("orphan");
    ch[it->second].push_back(i); }
  for (int i = 0; i < (int)nodes.size(); i++) {
    const Node& p = nodes[i]; const Box& pb = p.b; char c = p.kind;
    if (c == 'P' || c == 'K' || c == 'Q' || c == 'L' || c == 'U') { if (!ch[i].empty()) die("leaf with children"); continue; }
    Dv o; if (!derive(pb, o)) die("internal node on infeasible box (unexpected)");
    if (c == 'S') {
      if (ch[i].size() != 2) die("split needs 2 children");
      const Box& a = nodes[ch[i][0]].b; const Box& b = nodes[ch[i][1]].b;
      ll w = p.e1; ll mid = p.e2;
      Box A = pb, Bb = pb;
      if (w == 100) { if (!(pb.vlo <= mid && mid <= pb.vhi)) die("v mid"); A.vhi = mid; Bb.vlo = mid; }
      else if (w == 101) { if (pb.ray || !(pb.dlo <= mid && mid <= pb.dhi)) die("d mid"); A.dhi = mid; Bb.dlo = mid; }
      else if (w >= 0 && w < pb.m) {
        // children may use the derived interval [o.lo,o.hi] of the parent (sound tightening)
        if (!(o.lo[w] <= mid && mid <= o.hi[w])) die("w mid");
        if (a.lo[w] > o.lo[w] || a.hi[w] < mid || b.lo[w] > mid || b.hi[w] < o.hi[w]) die("w split gap");
        A.lo[w] = a.lo[w]; A.hi[w] = a.hi[w]; Bb.lo[w] = b.lo[w]; Bb.hi[w] = b.hi[w];
      } else die("split var");
      if (memcmp(&A, &a, sizeof A) || memcmp(&Bb, &b, sizeof Bb)) die("split child mismatch");
    } else if (c == 'X') {
      ll t = p.e1; int start = 0; bool haveCap = false; vector<pair<int, int>> iv;
      for (int q : ch[i]) {
        const Box& cb = nodes[q].b;
        if (cb.m == pb.m) {
          Box E = pb; E.cap = cb.cap;
          if (memcmp(&E, &cb, sizeof E) || t < 0 || cb.cap != t || haveCap) die("cap child");
          haveCap = true;
        } else if (cb.m == pb.m + 1) {
          Box E = pb; E.m = cb.m; E.lo[pb.m] = cb.lo[pb.m]; E.hi[pb.m] = cb.hi[pb.m]; E.cap = cb.cap;
          if (memcmp(&E, &cb, sizeof E)) die("peel child mismatch");
          if (cb.cap < cb.hi[pb.m]) die("peel child cap below its step");
          iv.push_back({cb.lo[pb.m], cb.hi[pb.m]});
        } else die("bad child m");
      }
      if (t >= 0 && !haveCap) die("missing cap child");
      if (haveCap) start = (int)t;
      sort(iv.begin(), iv.end()); ll reach = start;
      for (auto& pr : iv) { if (pr.first > reach) die("peel gap"); reach = max<ll>(reach, pr.second); }
      if (reach < o.cap) die("peel does not reach cap");
    } else die("kind");
  }
  printf("ACCEPT nodes=%zu pruned=%lld blackbox=%lld quad=%lld pl=%lld peel=%lld split=%lld unresolved=%lld corner_checks=%lld\n",
         nodes.size(), nP, nK, nQ, nL, nX, nS, nU, ncorner);
  if (nU) { printf("COVER INCOMPLETE: %lld unresolved leaves\n", nU); return 3; }
  return 0;
}
