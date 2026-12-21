// Auditor CVB: epsilon-aware checker for worker CV's n=0 cover certificates (target: four-tail sum <= 1 - EN/ED).
// Derived from src/r5CVA_check.cpp (auditor CVA, not the cover's author); every retained line re-derived by CVB
// (memos/audit_cover_n0_eps.md Stage 1/Stage 2). Budget enters ONLY through K_i = ED*H_i + EN*C (cell bound of
// ED*(H + eps*C)), the Q and L inequalities written with K_i, and the K-leaf admissibility EN/ED <= eps_K.
// Takes from the certificate only tree structure (id, parent, kind, box) and leaf witnesses (J,t for Q; J,D,N,F for L).
// Usage: r6CVB_check [-partial] [-eps EN ED] certfile...   (default eps = 0/1)
#include <bits/stdc++.h>
using namespace std;
typedef long long ll; typedef __int128 LL;
static const ll W = 256, W2 = 2 * 256 * 256;  // tau in units 1/(2W^2)
struct Box { ll vlo, vhi, dlo, dhi; int ray; ll cap; int m; ll lo[16], hi[16]; };
struct Node { ll id, parent; char kind; Box b; vector<ll> data; int file; ll line; };
static vector<Node> nodes; static unordered_map<ll, int> idx;
static ll nfail = 0; static bool VERB = false, PARTIAL = false;
static ll EN = 0, ED = 1;                       // epsilon = EN/ED
static const ll EKN = 3940830351171LL, EKD = 1000000000000000000LL; // eps_K = 1 - 999996059169648829/10^18 (Stage 1 (3))
static map<char, ll> failkind; static ll qA = 0, qB = 0, qFeas = 0, lA = 0, lB = 0;
static void fail(const Node& n, const string& why) {
  nfail++; failkind[n.kind]++; if (nfail <= 40) printf("FAIL id=%lld kind=%c line=%lld: %s\n", n.id, n.kind, n.line, why.c_str());
}
static ll fdiv(ll a, ll b) { ll q = a / b, r = a % b; if (r && ((r < 0) != (b < 0))) q--; return q; }
static ll cdiv(ll a, ll b) { return -fdiv(-a, b); }
static ll isqrt_ceil(ll x) { if (x <= 0) return 0; ll r = (ll)sqrtl((long double)x); while (r * r > x) r--; while (r * r < x) r++; return r; }

struct Der { bool feas; ll lo[16], hi[16], cap; ll Uw2; ll Ustar; ll tau[4]; };
// D2: sound tightening; feas=false only if provably empty.
static Der derive(const Box& B) {
  Der o; o.feas = true; int m = B.m; ll ub = W;  // every residual step <= 1
  if (!B.ray) {
    ll num = 2 * W * B.vhi + (W - B.dlo) * (W - B.dlo) - 2 * W * W; // 4W * (W*bbar)
    if (num <= 0) { o.feas = false; return o; }  // b <= 0 impossible (v>=1/4 => b>=r1>0)
    ub = min(ub, cdiv(num, 4 * W));
  }
  for (int k = 0; k < m; k++) { o.hi[k] = min(B.hi[k], ub); ub = o.hi[k]; }
  ll cap = min(B.cap, ub);
  for (int k = m - 1; k >= 0; k--) { o.lo[k] = max<ll>(0, B.lo[k]); if (k + 1 < m) o.lo[k] = max(o.lo[k], o.lo[k + 1]); }
  for (int k = 0; k < m; k++) if (o.lo[k] > o.hi[k]) { o.feas = false; return o; }
  ll s = 0, sh = 0; for (int k = 0; k < m; k++) { s += o.lo[k] * o.lo[k]; sh += o.hi[k] * o.hi[k]; }
  ll U = W * B.vhi - s; if (U < 0) { o.feas = false; return o; }   // W^2 * Var X upper bound
  cap = min(cap, isqrt_ceil(U)); if (cap < 0) cap = 0;
  if (cap == 0 && W * B.vlo > sh) { o.feas = false; return o; }
  o.cap = cap; o.Uw2 = U; o.Ustar = max<ll>(1, U);
  ll lo1 = m ? o.lo[0] : 0;
  ll t2a = W2 + 4 * W * lo1;
  ll t2b = B.ray ? 2 * W * B.vlo + W * W : 2 * W * B.vlo + (W - B.dhi) * (W - B.dhi);
  ll t2 = max(t2a, t2b);
  ll t3 = max(t2 + 4 * W * B.dlo, 2 * W * B.vlo + (W + B.dlo) * (W + B.dlo));
  o.tau[0] = W2; o.tau[1] = t2; o.tau[2] = t3; o.tau[3] = t2 + t3 - W2;
  return o;
}
// D3 groups. neg bit 0 = a, bit 1 = b, bit 2+k = r_{k+1}; returns group id or -1, and cap.
static int group_of(int m, int neg) {
  int pc = __builtin_popcount(neg);
  if (m == 3) return (pc == 1 && neg != 1) ? 0 : -1;
  if (m == 4) return ((pc == 1 && neg < 16) || neg == (16 | 32)) ? 0 : -1;
  if (m == 6) return pc == 2 ? 0 : -1;
  if (m == 8) return (!(neg & 1) && pc == 3) ? 0 : -1;
  return -1;
}
static ll group_cap(int m) { if (getenv("CVB_NOCAPS")) return LLONG_MAX; return m == 3 ? 5 : m == 4 ? 9 : m == 6 ? 42 : m == 8 ? 112 : LLONG_MAX; }

// H_i (counts) for i=0..N; H_N = 3C (exterior).
static vector<ll> cellH(const Box& B, const Der& d, ll J, ll N) {
  int m = B.m; ll C = 1LL << m; int P = m + 2;
  vector<ll> dall(N + 2, 0), dg(N + 2, 0);
  for (int neg = 0; neg < (1 << P); neg++) {
    int lead = (neg & 1) * 2 + ((neg >> 1) & 1);  // a minus -> +2, b minus -> +1 : tau index 0..3
    ll Sp = 0; for (int k = 0; k < m; k++) Sp += ((neg >> (2 + k)) & 1) ? -d.lo[k] : d.hi[k];
    ll Q = d.tau[lead] - 2 * W * Sp;                // q = Q/(2W^2)
    ll i0 = fdiv(J * Q, W2);                        // win+ in cell i iff i >= i0 ; win- iff i <= -i0-1
    vector<ll>& D = (group_of(m, neg) >= 0) ? dg : dall;
    ll a = max<ll>(0, i0); if (a < N) { D[a] += 1; D[N] -= 1; }
    ll bnd = min<ll>(N - 1, -i0 - 1); if (bnd >= 0) { D[0] += 1; D[bnd + 1] -= 1; }
  }
  vector<ll> H(N + 1); ll ca = 0, cg = 0, gc = group_cap(m);
  for (ll i = 0; i < N; i++) { ca += dall[i]; cg += dg[i]; ll tot = ca + min(cg, gc) - C; H[i] = min(tot, 3 * C); }
  H[N] = 3 * C; return H;
}
static ll Nstar(const Box& B, ll J) { return (B.vhi <= 7 * W / 2) ? 6 * J : 16 * J; }
static ll corners_total = 0;
static bool checkQ(const Node& n, const Der& d) {
  if (n.data.size() != 3) { fail(n, "Q data"); return false; }
  ll J = n.data[0], tn = n.data[1], td = n.data[2];
  if (!(J == 8 || J == 16 || J == 32)) { fail(n, "Q J"); return false; }
  if (tn < 0 || td <= 0) { fail(n, "Q t sign"); return false; }
  ll N = Nstar(n.b, J); vector<ll> H = cellH(n.b, d, J, N); ll C = 1LL << n.b.m;
  ll Bq = cdiv(2 * J * J * d.Ustar, W * W);
  // K_i = ED*H_i + EN*C >= ED*(H+eps C) on cell i. Test: exists t>=0 with K_i <= ED*t*(2i^2-B) for all i.
  bool A = true, Bc = true;       // stored witness: t = tn/td (A) or t = tn/(td*ED) (B); both are instances of the lemma
  LL ln = 0, ld = 1, un = 0, ud = 0; bool feas = true;  // witness-free: lower bound ln/ld on ED*t, upper un/ud (ud==0: none)
  for (ll i = 0; i <= N; i++) {
    LL K = (LL)ED * H[i] + (LL)EN * C; ll w = 2 * i * i - Bq;
    if (K * td > (LL)ED * tn * w) A = false;
    if (K * td > (LL)tn * w) Bc = false;
    if (w > 0) { if (K * ld > ln * w) { ln = K; ld = w; } }
    else if (w == 0) { if (K > 0) feas = false; }
    else { if (K > 0) feas = false; else { LL a = -K, b = -w; if (ud == 0 || a * ud < un * b) { un = a; ud = b; } } }
  }
  if (feas && ud != 0 && ln * ud > un * ld) feas = false;
  if (A) qA++; if (Bc) qB++; if (feas) qFeas++;
  if ((A || Bc) && !feas) { printf("INTERNAL: witness passes but feasibility fails id=%lld\n", n.id); nfail++; }
  if (!(A || Bc)) { fail(n, feas ? "Q stored t fails (a valid t exists)" : "Q: no t>=0 exists at this budget"); return false; }
  return true;
}
static bool checkL1(const Node& n, const Der& d, const vector<ll>& H, ll J, LL Delta, ll N, const vector<ll>& F, string& why, ll& cc) {
  // f(i/J) = J*F_i/Delta. Ghat_i = ED*i*F_i - Delta*K_i  (= ED*Delta*lower bound of G on cell i), K_i = ED*H_i + EN*C.
  ll C = 1LL << n.b.m; vector<LL> G(N + 1);
  for (ll i = 0; i <= N; i++) { G[i] = (LL)ED * i * F[i] - Delta * ((LL)ED * H[i] + (LL)EN * C); if (G[i] < 0) { why = "G<0 at " + to_string(i); return false; } }
  ll M = cdiv(2 * J * d.cap, W); ll Bq = cdiv(2 * J * J * d.Ustar, W * W);
  auto g = [&](ll j) -> LL { if (j > N) j = N; if (j < -N - 1) j = -N - 1; ll a = max(j, -j - 1); return G[a]; };
  auto Fx = [&](ll x) -> LL { return x >= 0 ? (LL)F[x] : -(LL)F[-x]; };
  cc = 0;
  for (ll x = -N; x <= N; x++) {
    for (ll y = x + 1; y <= min(N, x + M); y++) {
      LL best = -1; bool any = false;
      for (ll i = x - 1; i <= x; i++) for (ll j = y - 1; j <= y; j++) {
        if (i < -N - 1 || j > N || j < i || j - i > M) continue;
        LL s = g(i) + g(j); if (!any || s < best) { best = s; any = true; }
      }
      if (!any) continue;
      cc++;
      if ((LL)ED * Bq * (Fx(y) - Fx(x)) > (LL)(y - x) * best) { why = "corner x=" + to_string(x) + " y=" + to_string(y); return false; }
    }
  }
  return true;
}
static bool checkL(const Node& n, const Der& d) {
  if (n.data.size() < 3) { fail(n, "L data"); return false; }
  ll J = n.data[0], Dd = n.data[1], N = n.data[2];
  if (!(J == 8 || J == 16 || J == 32) || Dd <= 0 || Dd > 1000000000000LL || N != Nstar(n.b, J) || (ll)n.data.size() != 3 + N) { fail(n, "L header"); return false; }
  vector<ll> F(N + 1); F[0] = 0; for (ll i = 1; i <= N; i++) F[i] = n.data[2 + i];
  for (ll i = 1; i <= N; i++) if (F[i] < F[i - 1]) { fail(n, "F not monotone"); return false; }
  for (ll i = 1; i <= N; i++) if (F[i] > 4000000000000000000LL) { fail(n, "F out of range"); return false; }
  vector<ll> H = cellH(n.b, d, J, N);
  string whyA, whyB; ll ccA = 0, ccB = 0;
  bool A = checkL1(n, d, H, J, (LL)Dd, N, F, whyA, ccA);            // scale Delta = D
  bool Bc = (ED == 1) ? A : checkL1(n, d, H, J, (LL)Dd * ED, N, F, whyB, ccB);  // scale Delta = D*ED
  if (A) lA++; if (Bc) lB++;
  if (!(A || Bc)) { fail(n, "L fails: [Delta=D] " + whyA + " ; [Delta=D*ED] " + (ED == 1 ? whyA : whyB)); return false; }
  corners_total += A ? ccA : ccB; return true;
}
static bool checkK(const Node& n, const Der& d) {
  ll c = n.b.m ? d.hi[0] : d.cap;
  if (n.b.vlo < 64) return false;                              // s <= 2 needs v >= 1/4 (margin exists only for s <= 2)
  if ((LL)EN * EKD > (LL)EKN * ED) return false;               // budget: eps <= eps_K
  return (n.b.vhi * 2 <= 7 * W) && ((LL)10000 * c * c <= (LL)1156 * n.b.vlo * W);
}
// containment of intervals: child [cl,ch] superset of [pl,ph]
static bool sup(ll cl, ll ch, ll pl, ll ph) { return cl <= pl && ch >= ph; }
// child covers parent (tightened) except possibly coordinate 'skip' (-1 none). coords: 0=v,1=d,2..=r_k
static bool contains_except(const Box& c, const Box& p, const Der& pd, int skip, bool checkcap) {
  if (c.ray != p.ray) return false;
  if (skip != 0 && !sup(c.vlo, c.vhi, p.vlo, p.vhi)) return false;
  if (!p.ray && skip != 1 && !sup(c.dlo, c.dhi, p.dlo, p.dhi)) return false;
  if (p.ray && c.dlo > p.dlo) return false;
  for (int k = 0; k < p.m; k++) if (skip != 2 + k && !sup(c.lo[k], c.hi[k], pd.lo[k], pd.hi[k])) return false;
  if (checkcap && c.cap < pd.cap) return false;
  return true;
}
int main(int argc, char** argv) {
  vector<string> files; for (int i = 1; i < argc; i++) { if (string(argv[i]) == "-v") VERB = true; else if (string(argv[i]) == "-partial") PARTIAL = true;
    else if (string(argv[i]) == "-eps" && i + 2 < argc) { EN = atoll(argv[i + 1]); ED = atoll(argv[i + 2]); i += 2; } else files.push_back(argv[i]); }
  if (EN < 0 || ED <= 0 || ED > 1000000000000LL || EN > ED) { printf("bad eps\n"); return 3; }
  set<pair<int,int>> roots; vector<int> rootnodes;
  for (int f = 0; f < (int)files.size(); f++) {
    FILE* fp = fopen(files[f].c_str(), "r"); if (!fp) { printf("cannot open %s\n", files[f].c_str()); return 3; }
    static char buf[1 << 20]; ll line = 0; int pendingRoot = 0;
    while (fgets(buf, sizeof buf, fp)) {
      line++; size_t L = strlen(buf); if (L && buf[L - 1] != '\n' && !feof(fp)) { printf("line too long %lld\n", line); return 3; }
      if (buf[0] == 'R') { int k, j; if (sscanf(buf, "R %d %d", &k, &j) != 2) { printf("bad R\n"); return 3; }
        if (!roots.insert({k, j}).second) { printf("duplicate root %d %d\n", k, j); nfail++; } pendingRoot = 1; continue; }
      Node n; n.file = f; n.line = line; char* p = buf; char* e;
      n.id = strtoll(p, &e, 10); p = e; n.parent = strtoll(p, &e, 10); p = e;
      while (*p == ' ') p++; n.kind = *p++;
      Box& B = n.b; memset(&B, 0, sizeof B);
      B.vlo = strtoll(p, &e, 10); p = e; B.vhi = strtoll(p, &e, 10); p = e; B.dlo = strtoll(p, &e, 10); p = e; B.dhi = strtoll(p, &e, 10); p = e;
      B.ray = (int)strtoll(p, &e, 10); p = e; B.cap = strtoll(p, &e, 10); p = e; B.m = (int)strtoll(p, &e, 10); p = e;
      if (B.m < 0 || B.m > 12) { printf("bad m line %lld\n", line); return 3; }
      for (int k = 0; k < B.m; k++) { B.lo[k] = strtoll(p, &e, 10); p = e; B.hi[k] = strtoll(p, &e, 10); p = e; }
      while (*p == ' ') p++;
      if (*p == '|') { p++; while (true) { ll x = strtoll(p, &e, 10); if (e == p) break; n.data.push_back(x); p = e; } }
      if (pendingRoot) { if (n.parent != -1) { printf("root expected line %lld\n", line); nfail++; } pendingRoot = 0; }
      else if (n.parent == -1) { printf("root without R line %lld\n", line); nfail++; }
      if (idx.count(n.id)) { printf("duplicate id %lld\n", n.id); nfail++; continue; }
      idx[n.id] = nodes.size(); nodes.push_back(n);
    }
    fclose(fp);
  }
  // roots: exactly k=0..155, j=0..16 with the right boxes
  for (int k = 0; k < 156; k++) for (int j = 0; j <= 16; j++) if (!roots.count({k, j}) && !PARTIAL) { printf("missing root %d %d\n", k, j); nfail++; }
  if (roots.size() != 156 * 17 && !PARTIAL) { printf("root count %zu\n", roots.size()); nfail++; }
  vector<vector<int>> ch(nodes.size());
  set<pair<ll,int>> rootboxes;  // (vlo, j)
  for (int i = 0; i < (int)nodes.size(); i++) {
    Node& n = nodes[i];
    if (n.parent == -1) {
      const Box& B = n.b; int j = B.ray ? 16 : (int)(B.dlo / 16);
      bool ok = B.m == 0 && B.cap >= W && (B.vlo - 64) % 16 == 0 && B.vlo >= 64 && B.vhi == B.vlo + 16 && B.vlo <= 64 + 16 * 155 &&
                (B.ray ? (B.dlo == 2 * W) : (B.dlo == 16 * j && B.dhi == B.dlo + 16 && j < 16));
      if (!ok) fail(n, "bad root box");
      else if (!rootboxes.insert({B.vlo, j}).second) fail(n, "duplicate root box");
      continue;
    }
    auto it = idx.find(n.parent); if (it == idx.end()) { fail(n, "orphan"); continue; }
    ch[it->second].push_back(i);
  }
  if (rootboxes.size() != roots.size() || (rootboxes.size() != 156 * 17 && !PARTIAL)) { printf("root boxes %zu\n", rootboxes.size()); nfail++; }
  // reachability: every node reached from a root exactly once (parent pointers form a forest by construction)
  map<char, ll> cnt;
  for (int i = 0; i < (int)nodes.size(); i++) {
    Node& n = nodes[i]; cnt[n.kind]++;
    Der d = derive(n.b);
    if (n.b.ray && n.b.dlo != 2 * W) fail(n, "ray dlo");
    if (!n.b.ray && (n.b.dlo < 0 || n.b.dhi > W || n.b.dlo > n.b.dhi)) fail(n, "d interval");
    if (n.b.vlo > n.b.vhi || n.b.vlo < 1) fail(n, "v interval");   // v > 0 is used by the b>0 prune; containment via parent
    bool leaf = (n.kind == 'P' || n.kind == 'K' || n.kind == 'Q' || n.kind == 'L');
    if (leaf && !ch[i].empty()) fail(n, "leaf with children");
    switch (n.kind) {
      case 'P': if (d.feas) fail(n, "pruned but not provably empty"); break;
      case 'K': if (!d.feas) break; if (!checkK(n, d)) fail(n, "black-box hypotheses fail"); break;
      case 'Q': if (!d.feas) break; checkQ(n, d); break;
      case 'L': if (!d.feas) break; checkL(n, d); break;
      case 'X': {
        if (!d.feas) break;  // empty parent: nothing to cover
        // configurations: r_{m+1} in [0, d.cap]. Children: same-m (cover r_{m+1} <= child cap) or m+1 peel.
        ll samecap = -1; vector<pair<ll,ll>> iv;
        for (int c : ch[i]) {
          const Box& cb = nodes[c].b;
          if (cb.m == n.b.m) { if (contains_except(cb, n.b, d, -1, false)) samecap = max(samecap, cb.cap); else fail(nodes[c], "peel same-m child does not contain parent"); }
          else if (cb.m == n.b.m + 1) {
            if (!contains_except(cb, n.b, d, -1, false)) { fail(nodes[c], "peel child does not contain parent"); continue; }
            ll l = cb.lo[n.b.m], u = cb.hi[n.b.m];
            if (cb.cap < min(u, d.cap)) { fail(nodes[c], "child cap below its step"); continue; }
            iv.push_back({l, u});
          } else fail(nodes[c], "peel child wrong m");
        }
        sort(iv.begin(), iv.end()); bool ok = true;
        // careful sweep: covered set must include [0, d.cap]
        { ll r = samecap; bool zero = samecap >= 0; for (auto& pr : iv) { if (!zero) { if (pr.first <= 0) { zero = true; r = pr.second; } else break; } else { if (pr.first <= r) r = max(r, pr.second); else break; } }
          ok = zero && r >= d.cap; }
        if (!ok) fail(n, "peel children do not cover [0,cap]");
        break; }
      case 'S': {
        if (!d.feas) break;
        if (ch[i].size() != 2) { fail(n, "split needs 2 children"); break; }
        const Box& c1 = nodes[ch[i][0]].b; const Box& c2 = nodes[ch[i][1]].b;
        if (c1.m != n.b.m || c2.m != n.b.m) { fail(n, "split child m"); break; }
        bool ok = contains_except(c1, n.b, d, -1, true) || contains_except(c2, n.b, d, -1, true);
        for (int s = 0; s < 2 + n.b.m && !ok; s++) {
          if (!contains_except(c1, n.b, d, s, true) || !contains_except(c2, n.b, d, s, true)) continue;
          ll pl, ph, l1, h1, l2, h2;
          if (s == 0) { pl = n.b.vlo; ph = n.b.vhi; l1 = c1.vlo; h1 = c1.vhi; l2 = c2.vlo; h2 = c2.vhi; }
          else if (s == 1) { if (n.b.ray) continue; pl = n.b.dlo; ph = n.b.dhi; l1 = c1.dlo; h1 = c1.dhi; l2 = c2.dlo; h2 = c2.dhi; }
          else { int k = s - 2; pl = d.lo[k]; ph = d.hi[k]; l1 = c1.lo[k]; h1 = c1.hi[k]; l2 = c2.lo[k]; h2 = c2.hi[k]; }
          if (l1 > l2) { swap(l1, l2); swap(h1, h2); }
          if (l1 <= pl && h1 >= l2 && max(h1, h2) >= ph) ok = true;
        }
        if (!ok) fail(n, "split children do not cover parent");
        break; }
      default: fail(n, string("unknown/unresolved kind ") + n.kind);
    }
    if (!leaf && n.kind != 'X' && n.kind != 'S') {}
    if ((n.kind == 'X' || n.kind == 'S') && ch[i].empty()) fail(n, "internal node without children");
  }
  // every node must descend from a root (detect cycles / parents pointing at leaves handled above)
  ll unreached = 0; { vector<char> seen(nodes.size(), 0); vector<int> st; for (int i = 0; i < (int)nodes.size(); i++) if (nodes[i].parent == -1) st.push_back(i);
    while (!st.empty()) { int x = st.back(); st.pop_back(); if (seen[x]) continue; seen[x] = 1; for (int c : ch[x]) st.push_back(c); }
    for (int i = 0; i < (int)nodes.size(); i++) if (!seen[i]) unreached++; }
  if (unreached) { printf("unreached nodes %lld\n", unreached); nfail++; }
  printf("eps=%lld/%lld %s nodes=%zu", EN, ED, nfail ? "REJECT" : "ACCEPT", nodes.size());
  for (auto& kv : cnt) printf(" %c=%lld", kv.first, kv.second);
  printf(" corner_tests=%lld failures=%lld", corners_total, nfail);
  printf(" failed_by_kind:"); for (auto& kv : failkind) printf(" %c=%lld", kv.first, kv.second);
  printf(" | Q: witness_scaleA=%lld witness_scaleB=%lld exists_t=%lld | L: scaleD=%lld scaleD*ED=%lld | roots=%zu unreached=%lld\n", qA, qB, qFeas, lA, lB, rootboxes.size(), unreached);
  return nfail ? 2 : 0;
}
