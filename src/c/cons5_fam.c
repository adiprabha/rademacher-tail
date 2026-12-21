/* cons5_fam.c -- float SCREEN for families
 *   A: (K1,K2,K3,1^k)        K1>=K2>=K3>=1
 *   B: (K1,K2,1^k,2^j)       K1>=K2>=2, j>=1
 * Thresholds are exact integers: t = isqrt(2Q)+1 (integer isqrt, verified by
 * integer squaring), hit iff tail >= t - h.  Tail survival H(s)=P(tail>=s) is
 * computed by the recursion H_k(s) = (H_{k-1}(s-1)+H_{k-1}(s+1))/2 in double.
 * Error bound: values lie in [0,1]; one step adds <= 2^-53 absolute (one
 * rounded addition, exact halving), so after N steps |err| <= N*2^-53.  With
 * N <= 2e5 that is < 2.3e-11 per term; a sum of <= 8 terms (B: <= 4) plus
 * <= 8 rounded additions has |err| < 2e-10.  A vector is SHORTLISTED (sent
 * to the exact Python checker) iff fsum >= 1 - 1e-8 where fsum = sum over head
 * patterns of H(t-h); otherwise exact sum < 1 - 1e-8 + 2e-10 < 1: not a
 * counterexample.  (Pr = sum/8 for A; Pr = sum/4 for B with sum over 4 heads,
 * so the B test is fsum4 >= 1/2*(1-1e-8)*2 ... see code: B uses 2*fsum4.)
 * Output: shortlist lines + summary lines to stdout.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static long isqrtl_(long v) {
    long s = (long)sqrt((double)v);
    while (s * s > v) s--;
    while ((s + 1) * (s + 1) <= v) s++;
    return s;
}

#define NTOP 20
typedef struct { double v; int a, b, c, k, j; } top_t;
static top_t top[NTOP];
static void top_ins(double v, int a, int b, int c, int k, int j) {
    if (v <= top[NTOP - 1].v) return;
    int i = NTOP - 1;
    while (i > 0 && top[i - 1].v < v) { top[i] = top[i - 1]; i--; }
    top[i].v = v; top[i].a = a; top[i].b = b; top[i].c = c; top[i].k = k; top[i].j = j;
}

/* H array: index s+OFF, valid s in [-L, L]; s<-L ->1 (beyond support), s>L ->0 */
static double *H, *Hn;
static long OFF, L;
static inline double get(long s) {
    if (s <= -L) return 1.0;
    if (s > L) return 0.0;
    return H[s + OFF];
}
/* add one +-1 summand: support L -> L+1 */
static void step1(void) {
    long nl = L + 1;
    for (long s = -nl; s <= nl; s++) {
        double a = get(s - 1), b = get(s + 1);
        Hn[s + OFF] = (a + b) * 0.5;
    }
    double *t = H; H = Hn; Hn = t; L = nl;
}

#define SL 0.99999999   /* 1 - 1e-8 */
/* exact part: for tail size <= EX all counts are exact __int128 */
#define EX 120
typedef __int128 i128;
static i128 Cb[EX + 1][EX + 1], Fp[EX + 1][EX + 1];
static void init_exact(void) {
    for (int k = 0; k <= EX; k++) {
        Cb[k][0] = 1;
        for (int i = 1; i <= k; i++) Cb[k][i] = (i == k) ? 1 : Cb[k - 1][i - 1] + Cb[k - 1][i];
        i128 a = 0;
        for (int i = 0; i <= k; i++) { a += Cb[k][i]; Fp[k][i] = a; }
    }
}
static inline long fl2(long x) { return x >= 0 ? x / 2 : -((-x + 1) / 2); }
static inline i128 FF(int k, long m) { if (m < 0) return 0; if (m >= k) return Fp[k][k]; return Fp[k][m]; }
/* exact top list (rank by long double ratio; ranking only, not a decision) */
typedef struct { long double v; int a, b, c, k, j; long long def; } etop_t;
static etop_t etop[NTOP], mtop[NTOP], ztop[NTOP];
static void etop_ins2(etop_t *etop, long double v, int a, int b, int c, int k, int j, long long def) {
    if (v <= etop[NTOP - 1].v) return;
    int i = NTOP - 1;
    while (i > 0 && etop[i - 1].v < v) { etop[i] = etop[i - 1]; i--; }
    etop[i].v = v; etop[i].a = a; etop[i].b = b; etop[i].c = c; etop[i].k = k; etop[i].j = j; etop[i].def = def;
}
#define etop_ins(...) etop_ins2(etop, __VA_ARGS__)
static long long defhist[12]; static long neq = 0, nX = 0, nexact = 0;
static void exact_rec(i128 cnt, int nexp, int a, int b, int c, int k, int j, int nh) {
    /* nexp: compare cnt with 2^nexp (= 2^(n-3)) */
    i128 half = ((i128)1) << nexp;
    nexact++;
    if (cnt > half) { nX++; printf("X %d %d %d %d %d\n", a, b, c, k, j); }
    else if (cnt == half) { neq++; printf("E %d %d %d %d %d\n", a, b, c, k, j); }
    else {
        i128 d = half - cnt;
        if (d <= 10) defhist[(int)d]++; else defhist[11]++;
        if (nexp + 3 >= 12) etop_ins((long double)cnt / (long double)half, a, b, c, k, j, d > 1000000000000LL ? -1 : (long long)d);
        if (nexp + 3 >= 12 && nh >= 3) etop_ins2(ztop, (long double)cnt / (long double)half, a, b, c, k, j, d > 1000000000000LL ? -1 : (long long)d);
        if (nexp + 3 >= 12 && nh >= 2) etop_ins2(mtop, (long double)cnt / (long double)half, a, b, c, k, j, d > 1000000000000LL ? -1 : (long long)d);
    }
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage\n"); return 2; }
    for (int i = 0; i < NTOP; i++) top[i].v = -1;
    long nshort = 0, nvec = 0;
    int dump = getenv("CONS5_DUMP") != NULL;
    init_exact();
    for (int i = 0; i < NTOP; i++) etop[i].v = mtop[i].v = ztop[i].v = -1;
    double bmax[6] = {-1, -1, -1, -1, -1, -1}; /* by r=V/K1^2 buckets */
    double bnd[6] = {0.25, 0.5, 1, 2, 4, 1e18};
    if (argv[1][0] == 'A') {
        /* A K1lo K1hi kmax cap   (k <= cap*K1^2) */
        int K1lo = atoi(argv[2]), K1hi = atoi(argv[3]); long kmax = atol(argv[4]);
        double cap = atof(argv[5]);
        long M = kmax + 4; OFF = M;
        H = calloc(2 * M + 3, sizeof(double)); Hn = calloc(2 * M + 3, sizeof(double));
        L = 0; H[OFF] = 1.0; /* k=0: P(0>=s)=1 for s<=0 ... s in [-0,0]: H(0)=1 */
        for (long k = 0; k <= kmax; k++) {
            if (k > 0) step1();
            /* k=0 handled: L=0, get(0)=1, get(s>0)=0, get(s<0)=1 OK */
            int K1s = K1lo;
            while (K1s <= K1hi && cap * (double)K1s * K1s < (double)k) K1s++;
            for (int a = K1s; a <= K1hi; a++)
                for (int b = 1; b <= a; b++)
                    for (int c = 1; c <= b; c++) {
                        long Q = (long)a * a + (long)b * b + (long)c * c + k;
                        long t = isqrtl_(2 * Q) + 1;
                        double f = get(t - a - b - c) + get(t - a - b + c) + get(t - a + b - c)
                                 + get(t - a + b + c) + get(t + a - b - c) + get(t + a - b + c)
                                 + get(t + a + b - c) + get(t + a + b + c);
                        nvec++;
                        if (dump) printf("D A %d %d %d %ld %.17g\n", a, b, c, k, f);
                        if (k <= EX) {
                            int kk = (int)k; i128 cnt = 0;
                            long hs[8] = {a+b+c, a+b-c, a-b+c, a-b-c, -a+b+c, -a+b-c, -a-b+c, -a-b-c};
                            int nh = 0;
                            for (int q = 0; q < 8; q++) { i128 x = FF(kk, fl2(k + hs[q] - t)); cnt += x; nh += (x > 0); }
                            exact_rec(cnt, kk, a, b, c, kk, 0, nh);
                        } else if (f >= SL) {
                            nshort++;
                            printf("S A %d %d %d %ld %.15f\n", a, b, c, k, f);
                        } else if (k + 3 >= 12) {
                            top_ins(f, a, b, c, (int)k, 0);
                            if (t - a - b + c <= L) etop_ins2(mtop, f, a, b, c, (int)k, 0, -2);
                            if (t - a + b - c <= L) etop_ins2(ztop, f, a, b, c, (int)k, 0, -2);
                            double r = (double)k / ((double)a * a);
                            for (int q = 0; q < 6; q++) if (r < bnd[q]) { if (f > bmax[q]) bmax[q] = f; break; }
                        }
                    }
            if (k % 5000 == 0) { fprintf(stderr, "A k=%ld nvec=%ld short=%ld\n", k, nvec, nshort); }
        }
    } else {
        /* B K1max jlo jhi kmax cap   (k+4j <= cap*K1^2, k<=kmax) */
        int K1max = atoi(argv[2]), jlo = atoi(argv[3]), jhi = atoi(argv[4]);
        long kmax = atol(argv[5]); double cap = atof(argv[6]);
        long M = kmax + 2 * (long)jhi + 6; OFF = M;
        H = calloc(2 * M + 3, sizeof(double)); Hn = calloc(2 * M + 3, sizeof(double));
        double *G = calloc(2 * M + 3, sizeof(double)); /* row of 1^j, stored at OFF */
        /* build 1^j row for j = 0..jlo-1 then iterate */
        L = 0; H[OFF] = 1.0;
        for (int j = 1; j < jlo; j++) step1();
        for (int j = jlo; j <= jhi; j++) {
            step1(); /* H is now the 1^j row, support L=j */
            long Lj = L;
            for (long s = -Lj; s <= Lj; s++) G[s + OFF] = H[s + OFF];
            /* tail = 2*S_j : P(2 S_j >= s) = P(S_j >= ceil(s/2)) ; support 2j */
            L = 2 * Lj;
            for (long s = -L; s <= L; s++) {
                long u = (s >= 0) ? (s + 1) / 2 : -((-s) / 2);
                double v = (u <= -Lj) ? 1.0 : (u > Lj ? 0.0 : G[u + OFF]);
                H[s + OFF] = v;
            }
            for (long k = 0; k <= kmax; k++) {
                if (k > 0) step1();
                long V = k + 4L * j;
                for (int a = 2; a <= K1max; a++) {
                    if (cap * (double)a * a < (double)V) continue;
                    for (int b = 2; b <= a; b++) {
                        long Q = (long)a * a + (long)b * b + V;
                        long t = isqrtl_(2 * Q) + 1;
                        double f = get(t - a - b) + get(t - a + b) + get(t + a - b) + get(t + a + b);
                        double f2 = 2.0 * f; /* compare count/2^n with 1/8: sum_h P / 4 vs 1/8 */
                        nvec++;
                        if (dump) printf("D B %d %d %ld %d %.17g\n", a, b, k, j, f2);
                        if (k + j <= EX) {
                            int kk = (int)k; i128 cnt = 0;
                            long hs[4] = {a+b, a-b, b-a, -a-b};
                            int nh = 0;
                            for (int q = 0; q < 4; q++) {
                                i128 x = 0;
                                for (int bb = 0; bb <= j; bb++) {
                                    long m = fl2(k + 2L*j - 4L*bb + hs[q] - t);
                                    if (m < 0) break;
                                    x += Cb[j][bb] * FF(kk, m);
                                }
                                cnt += x; nh += (x > 0);
                            }
                            exact_rec(cnt, kk + j - 1, a, b, 0, kk, j, nh);
                        } else if (f2 >= SL) {
                            nshort++;
                            printf("S B %d %d %ld %d %.15f\n", a, b, k, j, f2);
                        } else if (k + j + 2 >= 12) {
                            top_ins(f2, a, b, 0, (int)k, j);
                            if (t - a + b <= L) etop_ins2(mtop, f2, a, b, 0, (int)k, j, -2);
                            if (t + a - b <= L) etop_ins2(ztop, f2, a, b, 0, (int)k, j, -2);
                            double r = (double)V / ((double)a * a);
                            for (int q = 0; q < 6; q++) if (r < bnd[q]) { if (f2 > bmax[q]) bmax[q] = f2; break; }
                        }
                    }
                }
            }
            /* restore 1^j row for next j */
            L = Lj;
            for (long s = -M; s <= M; s++) H[s + OFF] = 0;
            for (long s = -Lj; s <= Lj; s++) H[s + OFF] = G[s + OFF];
            if (j % 10 == 0) fprintf(stderr, "B j=%d nvec=%ld short=%ld\n", j, nvec, nshort);
        }
    }
    printf("N nvec %ld nshort %ld nexact %ld neq %ld nX %ld\n", nvec, nshort, nexact, neq, nX);
    for (int q = 1; q < 12; q++) printf("H deficit %d%s %lld\n", q, q == 11 ? "+" : "", defhist[q]);
    for (int i = 0; i < NTOP; i++)
        if (etop[i].v >= 0) printf("U %.15Lf %d %d %d %d %d def %lld\n", etop[i].v, etop[i].a, etop[i].b, etop[i].c, etop[i].k, etop[i].j, etop[i].def);
    for (int i = 0; i < NTOP; i++)
        if (mtop[i].v >= 0) printf("W %.15Lf %d %d %d %d %d def %lld\n", mtop[i].v, mtop[i].a, mtop[i].b, mtop[i].c, mtop[i].k, mtop[i].j, mtop[i].def);
    for (int i = 0; i < NTOP; i++)
        if (ztop[i].v >= 0) printf("Z %.15Lf %d %d %d %d %d def %lld\n", ztop[i].v, ztop[i].a, ztop[i].b, ztop[i].c, ztop[i].k, ztop[i].j, ztop[i].def);
    for (int q = 0; q < 6; q++) printf("R bucket_lt %g max8Pr %.12f\n", bnd[q], bmax[q]);
    for (int i = 0; i < NTOP; i++)
        if (top[i].v >= 0) printf("T %.12f %d %d %d %d %d\n", top[i].v, top[i].a, top[i].b, top[i].c, top[i].k, top[i].j);
    return 0;
}
