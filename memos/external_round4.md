# The strict Rademacher tail at $\sqrt 2$

**A computer-assisted proof of the remaining cases of (9) · 21 December 2026**

## 1. Result, hypotheses and verification

Let the signs be independent and uniform, and let the coefficients be nonnegative in decreasing order, with $\sum_i a_i^2=1$. Signs of coefficients can be absorbed into the random signs, and we can append zeros. Write

$$
h=\sqrt2-a_1-a_2,\quad R=\sum_{i\ge3} a_i\varepsilon_i,\quad
n=\#\{i\ge3:a_i>h\},\quad
v=h^{-2}\!\!\sum_{i\ge3,\ a_i\le h}a_i^2
$$

when $h>0$. In particular, a coefficient equal to $h$ belongs to the small part.

**Theorem.** Taking Reduction (9) and Theorem 3 from the question as hypotheses, we have

$$
\boxed{\Pr\left(\sum_i a_i\varepsilon_i>\sqrt2\right)\le\frac18.}
$$

The proof uses Theorem 3 only on $n\ge3$ or $v\ge10$. It does not use the given two-value, lattice-unimodal or maximum-coefficient theorems. The two assumed results are not reverified here. The computation uses exact finite certificates. A formalization in a proof assistant remains separate work.

| Task | Certified result | Where to check |
|---|---|---|
| 1 | The smallest nonnegative sufficient $v_0$ is $0$ separately for $n=0,1,2$. In particular $n\ge2$ suffices without any additional restriction. | Sections 2–5 |
| 2 | Every residual with steps at most $h$ satisfies (9). | Sections 2, 3 and 6 |
| 3 | All ordered configurations with $n=1,2$ are covered, including variance zero and endpoint atoms. | Sections 4 and 5 |
| 4, conditional | For $\sigma^2=\operatorname{Var}R>0$, a direct four-tail polynomial certificate works if $a_3/\sigma\le347/1000$ and $h/\sigma\ge7/20$. | Section 6 |
| 4, global | The independent degree-15 argument with a separate eight-coordinate estimate proves strict improvement when $a_{\max}^2\le14161/80000$. | Section 7 |

The first three conclusions use a different estimate from the proposed optimization of $C_\eta(D,v)$. They give the endpoint of the feasible variance range. There is no unresolved parameter box and thus no worst vector in an unresolved box. The global result in Section 7 is the largest cutoff certified by the polynomial construction here. The optimal cutoff across variations of the method remains undetermined.

**Sharpness and endpoints.** The three equal weights give $n=1$, $v=0$ and probability $1/8$. For $n=2$, take $(15,15,5,2)/\sqrt{479}$. In the original integer units $30<\sqrt{958}<31$, so both residual steps exceed $h$ in those units. Only the two patterns with both 15s positive and the 5 positive win. This gives $2/16=1/8$ with $v=0$. These examples are sharp for the full ranges, without imposing a positive-central-mass restriction. The proof uses closed central intervals and strict tails throughout.

For an additional endpoint check, the unnormalized vector $(7,7,3,3,3,1)$ has threshold $\sqrt{252}\in(15,16)$ and total weight 24. A pattern wins exactly when the negative weights have sum at most 4. There are $1+1+3+3=8$ such patterns out of 64, according as the sum is $0,1,3,4$. Conversely two equal unit weights hit their threshold 2 but never exceed it. These exact counts are consistency checks, separate from the proof.

**How to check.** Extract the companion archive and run the following in the extracted directory with Python 3.9 or newer and a C++17 compiler available as `c++` or specified by `CXX`. Only the standard libraries are used. The scripts include all coefficient tables. No data download or optimization solver is needed.

```sh
python3 verify.py
```

The mathematical verification is the argument below together with the source files in the archive. The run log gives the check counts. The conditional polynomials are used in the proof of $n=0$. The global polynomial test can be run independently and is unnecessary for the first three tasks.

## 2. Normalization and the sign-flip estimate

By Cauchy–Schwarz $h\ge0$. If $h=0$, only two equal nonzero steps are possible and the strict tail vanishes. Hence take $h>0$. Use the given reduction, with $d_0=a_1-a_2$ in the original normalization,

$$
\Pr(|R|\le h)\ \ge\
\Pr(|R|>\sqrt2-d_0)+\Pr(|R|>\sqrt2+d_0)+\Pr(|R|>2\sqrt2-h). \tag{9}
$$

For Sections 3–5 divide all weights by $h$. Write $a=a_1/h$, $b=a_2/h$, $d=a-b$, and $U$ for the variance of the entire rescaled residual. From $(1+a+b)^2=2(a^2+b^2+U)$, the four thresholds in these units are

$$
t_1=1,\quad
t_2=1+2b=U+(d-1)^2/2,\quad
t_3=1+2a=U+(d+1)^2/2,\quad
t_4=t_2+t_3-1=2U+d^2.
$$

Equivalently the sum of the four two-sided strict tails is at most one. The small part always has variance $v$. In Section 3 it is the entire residual, so $U=v$.

Here is the common principle behind the finite proofs. If $X=\sum_i w_i\varepsilon_i$, $0<w_i\le c$, $X_i=X-w_i\varepsilon_i$, then for bounded $f$ and any $\lambda$,

$$
\mathbb E[X f(X-\lambda)]
 =\sum_i w_i^2\mathbb E
 \frac{f(X_i-\lambda+w_i)-f(X_i-\lambda-w_i)}{2w_i}. \tag{F}
$$

This is conditioning on one sign at a time. In particular let $\operatorname{Var}X\le V_*>0$, and let $f$ be bounded and nondecreasing, $J_*$ a bounded function, and $G(x)=xf(x)+J_*(x)\ge0$. If

$$
2V_*[f(y)-f(x)]\le(y-x)[G(x)+G(y)]
\qquad(0<y-x\le2c), \tag{S}
$$

then

$$
\mathbb E J_*(X-\lambda)\ge\lambda\mathbb E f(X-\lambda).
$$

Indeed the two endpoints in (F) with equal probabilities have law $X-\lambda$, so its right side is at most $\operatorname{Var}(X)\mathbb E G(X-\lambda)/V_*\le\mathbb E G(X-\lambda)$. We use $\lambda=0$ for odd functions and $\lambda\ge0$ for nonnegative functions. The empty sum also satisfies the conclusion.

**Why grid tests suffice.** Interpolate $f$ linearly on a uniform grid, with constant extensions. Bound $G$ from below by a constant on each cell. On a pair of cells the multiplied inequality (S) with these constants is affine. If the allowed separation is an integer number of mesh steps, the rectangle clipped by the separation strip has only grid corners as vertices. At equal endpoints the multiplied inequality holds identically. Thus exact tests at the other corners suffice for all real positions, including irrational coefficients. The sections below specify the endpoint conventions and the coverage of the exterior rays. This is a grid on auxiliary functions and parameter intervals, with no assumption that the original signs have lattice-valued sums.

## 3. No residual coefficient exceeds $h$

If $v\le1/4$, each of the four strict tails is bounded by $v$, since all thresholds are at least one. By the assumed Theorem 3 it remains to check $1/4\le v\le10$. The integer verification for this section is in `zero.cpp`.

### 3.1. Conditioning and counting

Peel off the first $m$ residual weights $1\ge r_1\ge\cdots\ge r_m\ge0$ with $b\ge r_1$, allowing zeros as padding. The remaining sum $X$ has variance $v-\sum r_i^2$. Set $C=2^m$, $T=1+a+b$, and $p=(a,b,r_1,\ldots,r_m)$. For each of the $4C$ sign patterns $\eta$ put

$$
u_\eta=\eta\cdot p-T,\qquad
N(y)=\#\{\eta:u_\eta+y>0\},\qquad
H(y)=N(y)+N(-y)-C .
$$

The original probability is $\mathbb E[N(X)]/(4C)$. By symmetry it suffices to show $\mathbb EH(X)\le0$. Also $H\le3C$, since changing every sign in $N(-y)$ makes its event $\eta\cdot p+y<-T$, disjoint from the event in $N(y)$.

To bound $H$ over a parameter box, each pattern can first be bounded separately. Joint counting improves four groups where many thresholds can be hit at once. We count wins for both $+y$ and $-y$, with $y\ge0$, including two copies when $y=0$. A useful observation is that any convex combination of sign rows whose mean vector has Euclidean norm at most $\sqrt2$ has weighted mean score at most zero. Indeed $T=\sqrt2\sqrt{\|p\|_2^2+\operatorname{Var}X}\ge\sqrt2\|p\|_2$.

| $m$ | Group of patterns | Maximum number of wins used across both shifts |
|---|---|---|
| 3 | Exactly one minus among $b,r_1,r_2,r_3$, with $a$ positive | 5 |
| 4 | A single minus among the first four positions, or minuses exactly at the last two positions | 9 |
| 6 | Exactly two minuses among the eight positions | 42 |
| 8 | First position positive, exactly three minuses among the remaining nine | 112 |

* For $m=3$ the scores from flipping $b,r_1,r_2$ are all nonpositive. For $r_2$ this follows from $r_1+r_3-r_2-1\le0$, and the other two flips subtract at least as much. Thus at most one row wins at $-y$, and at most four at $+y$.
* For $m=4$ give each of the four singleton rows weight $1/6$ and the double-minus row weight $1/3$. The mean vector has four entries $2/3$ and two entries $1/3$, of squared norm $2$. At least one row fails at $-y$.
* For $m=6$ partition the eight positions into four pairs. The four corresponding rows have mean vector $(1/2,\ldots,1/2)$ of squared norm $2$. Their scores sum to at most zero. If at most two exceed $y$, the two shifts give at most six wins. If three exceed $y$, the fourth is strictly below $-3y$ and there are at most six again. All four cannot exceed $y$. A uniformly random partition contains each pair with probability $1/7$, giving $6\cdot7=42$.
* For $m=8$ partition the last nine positions into three triples. The three corresponding rows have mean vector $(1,1/3,\ldots,1/3)$ of squared norm $2$. If at most one score exceeds $y$, there are at most four wins. If two exceed $y$, the third is below $-2y$ and again there are at most four. All three cannot exceed $y$. Each triple occurs with probability $3/\binom93=1/28$, giving $4\cdot28=112$.

### 3.2. Parameter coverage

For $1\le d\le2$ we may decrease $d$ to $2-d$, keeping $b$ and the residual unchanged and replacing $a$ by $b+2-d$. This preserves $1+2b=v+(d-1)^2/2$, so the new vector still satisfies the normalization identity in Section 2. The first two thresholds are unchanged and the last two decrease weakly. Hence proving the transformed case suffices. For $d\ge2$ we use the lower threshold bounds at $2$, retaining $b\ge r_1$ and the full step cap $1$. The joint counting bounds are always applied to the actual vector under consideration.

All interval endpoints in `zero.cpp` are expressed in units $1/W$ with $W=256$. The starting boxes have $v$ intervals of width $16/W$ covering $[1/4,10]$, and $d$ intervals of the same width covering $[0,1]$, plus a special entry for the whole ray $[2,\infty)$. The procedure `cover` works with closed boxes. Lower bounds on later weights propagate to earlier ones, and upper bounds propagate in the reverse direction. Inconsistent boxes are removed.

In the following formulas lower and upper bars denote actual endpoints after division by $W$. Use $d_-=2$ and $\min(d-1)^2=1$ for the ray. Write $r_-=\max_i\underline r_i$, zero for the empty list. The rational threshold lower bounds are

$$
\tau_1=1,\quad
\tau_2=\max\{1+2r_-,\,\underline v+\tfrac12\min(d-1)^2\},
$$

$$
\tau_3=\max\{\tau_2+2d_-,\,\underline v+\tfrac12(1+d_-)^2\},\qquad
\tau_4=\tau_2+\tau_3-1 .
$$

Here $d_-=\underline d$ on finite intervals. The integer array in `bounds` is $2W^2\tau_i$. For the variance of $X$ take the upper bound

$$
U_*=\max\{W^{-2},\,\overline v-\sum_i\underline r_i^2\},
$$

discarding a box if the second expression is negative. The positive floor keeps the verification valid also for zero variance.

On a finite $d$ interval the upper bound on $b$ is $(\overline v+\max(d-1)^2/2-1)/2$. The program converts it to mesh units by division truncated toward zero followed by adding one, so it can only be enlarged. On the ray this bound is omitted. Cap each step by one and by all preceding upper step bounds. Inconsistent lower bounds are rejected. The maximum unpeeled step is bounded further by $\sqrt{U_*}$ rounded upward to mesh units by integer square root. A nonpositive cap returned as infeasible can only come from the upper bound on $b$ or an inconsistent box. All peeled intervals have positive upper endpoints, and $v\ge1/4$ requires $b>0$.

The conditional certificate in Section 6 is used when $\overline v\le7/2$ and an upper bound $c$ for the first residual step satisfies

$$
10000c^2\le1156\underline v .
$$

In this test $c$ bounds the first peeled weight if present, and otherwise is the unpeeled cap. Indeed $c_*\le17/50<347/1000$ and $s=1/\sqrt v\ge\sqrt{2/7}>7/20$ in the notation of Section 6.

Whenever neither this test nor a direct certificate succeeds, the algorithm proceeds in one of two ways.

1. At depth eight, or at depth at least five with remaining cap below $72/W$, bisect the interval of largest weighted width, counting a weight interval twice and ignoring the unbounded ray. Check both children. If the weighted width in mesh units is at most four, the program halts with an error. This error is never reached.
2. Otherwise, try smaller caps for the remaining steps, by successively halving the integer cap and rounding down. If a certificate succeeds for cap $t/W$, it covers every remaining sum with largest step at most $t/W$. Condition on the next largest step over closed intervals of widths at most $8/W$ covering the rest up to the original cap. If no smaller cap succeeded, start those intervals at zero, including a padded zero if the remaining sum is empty.

Thus the choice of subdivisions affects efficiency only. Every successful certificate is for the whole indicated box, including shared boundaries. All divisions used to generate candidates are integer divisions. The accept-or-reject tests use integer comparisons.

### 3.3. Cell bounds and exact verification

Choose $J\in\{8,16,32\}$. Put $N_*=6J$ for $\overline v\le7/2$ and $N_*=16J$ otherwise. For the step cap $c'$ being tested, put

$$
M=\lceil 2Jc'\rceil,\qquad B=\lceil 2J^2 U_*\rceil,\qquad D=10^8 .
$$

The integer $H_i$ bounds $D H(y)$ from above for $i\le J|y|\le i+1$, $0\le i<N_*$. To construct it, choose one of the four leader patterns and one sign mask for the peeled weights. Let $\tau$ be the corresponding threshold lower bound and $S_+$ the sum of upper endpoints for positive peeled signs minus lower endpoints for negative ones. Write $q=\tau-S_+$. This mask can win for $+|y|$ only if $(i+1)/J>q$, and for $-|y|$ only if $-i/J>q$. The routine `scores` adds one count for each possible win using these strict tests, takes the minimum of the grouped count and its cap from Section 3.1, subtracts $C$, and scales by $D$. The code uses difference arrays for a suffix and a prefix of cells. Bit one denotes a positive peeled sign. In the two-bit leader index, a set low bit flips $b$ and a set high bit flips $a$. For $|y|\ge N_*/J$ take $H_{N_*}=3CD$.

**Quadratic test.** A nonnegative integer $t$ with

$$
H_i\le t(2i^2-B)\qquad (0\le i\le N_*)
$$

gives $D\mathbb EH(X)\le t(2J^2\mathbb EX^2-B)\le0$. This is the first test in `prove`.

**Piecewise-linear test.** The code searches for nondecreasing integers $F_i$ with $F_0=0$, and sets $f(i/J)=JF_i/D$ for $0\le i\le N_*$. Interpolate, extend constantly to the right and by oddness to the left. On the absolute-value cell with index $i$,

$$
D(yf(y)-H(y))\ge iF_i-H_i=:G_i.
$$

The formula includes the exterior cell. Verify $G_i\ge0$. In signed cells $j\le Jy<j+1$, use $g_j=G_{\max(j,-j-1)}$. Clip cell indices to $[-N_*-1,N_*]$, using the exterior bounds on the rays.

For two signed cells $i\le j\le i+M$ test all endpoint pairs $x\in\{i,i+1\}$, $y\in\{j,j+1\}$ within $[-N_*,N_*]$ and $0<y-x\le M$, extending $F$ by oddness. The exact test is

$$
B(F_y-F_x)\le(y-x)(g_i+g_j).
$$

These are exactly the sufficient corner tests for (S) with $J_*=-H$, $V_*=B/(2J^2)$ and $\lambda=0$. For a point beyond the finite grid, move it to the closest endpoint and keep its exterior lower bound. This leaves the function value fixed and only shortens the separation. Two points on the same exterior ray give zero slope. With half-open signed cells, indices more than $M$ apart cannot contain a pair with separation at most $M/J$. The cell bounds also hold on their closures, by the strict comparisons used in forming $H_i$.

The candidate construction makes at most six passes over the nodes, using upper bounds on successive $F_j$ and reducing preceding values to preserve monotonicity. Only the independent routine `verify` can accept a candidate. It recomputes the bounds and checks all the signed corners, without assumptions on how the candidate was found.

For clarity on integer size, $m\le8$, $N_*\le512$, $M\le64$, $B\le20480$ and $|H_i|\le7\cdot256D$. The candidate values retained are between zero and $100D$, so $|G_i|<6\cdot10^{12}$. The moment multiplier when nonnegative is at most $7\cdot256D$. Products in the tests and candidate formulas are below $10^{18}$ in absolute value. The smaller mesh and threshold calculations use 32-bit integers within range, with conversion before the large products. The C++ run was also repeated with undefined-behavior sanitization.

**Result.** The run visited 175,834 boxes, pruned 393, invoked the conditional estimate on 3,087 and accepted 78,939 quadratic and 82,203 piecewise-linear tests, the latter with 816,860,953 corner comparisons. A smaller-cap certificate and a continued subdivision can occur in the same call, so the test counts are not a partition of the box count. No coverage check failed. This proves (9) for $n=0$.

## 4. Exactly one residual coefficient exceeds $h$

Divide the coefficients and all thresholds in (9) by $h$. Write $a\ge b\ge c>1$ for the three largest rescaled coefficients and $Y$ for the sum of the remaining signed coefficients, each at most $1$. Put $\ell=c-1$, $d=a-b$, $v=\operatorname{Var}(Y)$ and $U=c^2+v$. The normalization gives $(1+a+b)^2=2(a^2+b^2+U)$, so the three right-hand thresholds in (9) become

$$
t_2=1+2b=U+(d-1)^2/2,\qquad t_3=1+2a=U+(d+1)^2/2,\qquad
t_4=t_3+2b=2U+d^2.
$$

By symmetry the central probability is $\Pr(\ell\le Y\le\ell+2)$, and each tail in (9) is $\Pr(Y>t_i-c)+\Pr(Y>t_i+c)$. Write $z=Y-\ell$. Since $b\ge c$, $d\ge0$ and $U-c-\ell=v+\ell^2$, the three lower thresholds $t_i-c-\ell$ for $z$ dominate, respectively,

$$
A=\max(2,v),\qquad B=\max(2,v+1/2),\qquad C=\max(B+2,2v+1).
$$

For the last bound use $2c^2-c-\ell=1+2c(c-1)$. The other thresholds exceed these by at least $2c\ge2$. It therefore suffices to show

$$
\mathbb E H(z)\ge0,\qquad
H(z)=\mathbf 1_{[0,2]}(z)-\sum_{t\in T}\mathbf 1_{\{z>t\}},\qquad T=(A,B,C,A+2,B+2,C+2).
$$

Only $0\le v\le 10$ needs checking by the assumed Theorem 3.

### Applying the certificate principle after translation

Let $X$ be a sum of independent signed steps of sizes $u_i\le R/N$, with variance at most $V/N^2$, and $y=X-\lambda$ for some $\lambda\ge0$. Let $J$ be a bounded score. It suffices to find bounded nonnegative functions $f,g$ satisfying

$$
y f(y)+J(y)\ge (V/N^2)g(y),\qquad
2(f(t)-f(s))\le (t-s)(g(s)+g(t))\quad(0<t-s\le2R/N).
$$

Indeed write $X_i=X-u_i\varepsilon_i$. Conditioning on all signs except $i$ gives

$$
\mathbb E[Xf(y)]
=\tfrac12\sum_i u_i\mathbb E[f(X_i+u_i-\lambda)-f(X_i-u_i-\lambda)]
\le\sum_i u_i^2\,\mathbb E g(y).
$$

Hence $\mathbb E J(y)\ge\lambda\mathbb E f(y)\ge0$. The empty sum is allowed.

### Rectangles and the optional extra sign

Let $w$ be the largest step of $Y$, or $0$ if there are none. The 84 rows in `one.py` encode closed rectangles $a_0/N\le v\le b_0/N$, $r/N\le w\le R/N$. The file uses $a,b$ for the rectangle indices $a_0,b_0$. Their union covers $[0,10]\times[0,1]$, checked on every elementary square of side $1/64$ since each $N$ divides $64$. Put

$$
A_0=\max(2N,a_0),\quad B_0=\max(2N,a_0+N/2),\quad C_0=\max(B_0+2N,2a_0+N),\quad
T_0=(A_0,B_0,C_0,A_0+2N,B_0+2N,C_0+2N).
$$

Thus $T_0/N$ bounds the six thresholds from below.

* If $r=0$, take $L=0$, $X=Y$, $\lambda=\ell$ and $\mathcal T=T_0$.
* If $r>0$, take $L=R$, write $Y=X+w\varepsilon$, and take $\lambda=\ell+R/N-w\ge0$. The two values of $z$ given $X$ are $y+R/N$ and $y+R/N-2w$. The corresponding central windows for $y$ are $[-R/N,2-R/N]$ and $[-R/N+2w,2-R/N+2w]$. They overlap because $w\le1$. Their union contains $[-R/N,2+(2r-R)/N]$ and their intersection contains $[R/N,2-R/N]$. For the two lists of tails take $\mathcal T$ to contain $q-R$ and $q+2r-R$ for every entry $q$ in $T_0$, retaining multiplicity.

In both cases $V=b_0 N-r^2$ gives $\operatorname{Var}(X)\le V/N^2$ and all its steps are at most $R/N$. Use

$$
J(y)=\mathbf 1_{\{-L\le Ny\le 2N+2r-L\}}
+\mathbf 1_{\{r>0,\ R\le Ny\le2N-R\}}
-\sum_{q\in\mathcal T}\mathbf 1_{\{Ny>q\}}.
$$

For $r=0$ this is at most $H(z)$. For $r>0$ it is at most $2\mathbb E[H(z)\mid X]$.

### Exact integer verification

Each row supplies an integer $E\ge4$ and a nonnegative nondecreasing integer list $F_i$, $-L\le i\le M=EN$, starting at $F_{-L}=0$. Set $S=10^9$ and linearly interpolate $f(i/N)=F_i/S$, extending constantly on both sides. For $-L\le i<M$ set

$$
D_i=\mathbf 1_{\{i<2N+2r-L\}}+\mathbf 1_{\{r>0,\ R\le i<2N-R\}}
-\#\{q\in\mathcal T:q\le i\},\quad
G_i=\min(iF_i,iF_{i+1})+NSD_i .
$$

Set $G_{-L-1}=0$ and $G_M=MF_M-NS|\mathcal T|$. Take $g(y)=NG_i/(VS)$ on $i\le Ny<i+1$, using the two exterior indices on $Ny<-L$ and $Ny\ge M$. Each $G_i$ is checked nonnegative. On each interior cell $J\ge D_i$ and $NSyf(y)\ge\min(iF_i,iF_{i+1})$ by monotonicity and nonnegativity. Thus the first certificate inequality holds, including the exterior cells by the constant extensions. Endpoints were weakened only in the safe direction.

For cells $i\le j\le i+2R$ the verifier checks

$$
2V(F_q-F_p)\le(q-p)(G_i+G_j)
$$

at all endpoint pairs $p\in\{i,i+1\}$, $q\in\{j,j+1\}$ in $[-L,M]$ with $0<q-p\le2R$. There are 1,034,734 such checks. The second certificate inequality is affine on the product of two cells when $G_i,G_j$ are fixed. Intersecting the closed unit grid square with the strip $0\le q-p\le 2R$ adds no vertices other than corners, since the boundary lines have integer intercepts. At $p=q$ the inequality is automatic. For pairs with an exterior point, move that point to the nearest grid endpoint, keeping its exterior $G$ value. This preserves $f$ and only shortens the distance, so the test remains sufficient. Two points in the same exterior interval are immediate. Half-open cells with $j>i+2R$ admit no pair in the required strip. This justifies every continuous inequality from the integer tests and proves the case $n=1$.

## 5. Exactly two residual coefficients exceed $h$

**Conclusion.** For $n=2$ the smallest nonnegative sufficient cutoff is $v_0=0$.

Divide all weights and thresholds by $h$, so the central threshold is one. Write $a\ge b\ge c_1\ge c_2>1$ for the leaders and large residual weights. Write $Y$ for the small-sign sum of variance $v$, each step at most one. Put

$$
x=c_1-c_2,\quad L=c_1+c_2,\quad
\Delta=c_1^2+c_2^2-L,\quad U=v+\Delta,\quad d=a-b.
$$

Write $Q(t)=\Pr(Y>t)$ and $P_z=\Pr(|Y-z|\le1)$. The last three scaled thresholds are

$$
t_2=L+U+(d-1)^2/2=1+2b,\quad
t_3=L+U+(d+1)^2/2,\quad
t_4=2L+2U+d^2=t_3+2b.
$$

Conditioning on the four sign assignments of the two large residual coefficients and using symmetry, the desired inequality is

$$
P_x+P_L\ge \sum_{i=2}^4\sum_{z\in(L,x,-x,-L)} Q(t_i-z),
$$

where the tuple is counted with multiplicity. For $v=0$ all cutoffs are positive, so the claim follows.

### Small shifted variance

Suppose $0<v+x^2\le1$. Write $W=Y+x\varepsilon$ and $s=\sqrt{v+x^2}$, using fresh independent fair signs $\varepsilon,\varepsilon'$. For the full theorem use strong induction on the number of coefficients. The empty sum has zero strict tail, and the other cases of the proof are independent of this induction. The sum $W+s\varepsilon'$ has two fewer coefficients than the original sum and norm $\sqrt2\,s$. Hence

$$
\tfrac12\Pr(W>s)\le\Pr(W+s\varepsilon'>2s)\le 1/8
$$

by conditioning and the induction hypothesis. Therefore

$$
P_x=\Pr(|W|\le1)\ge\Pr(|W|\le s)\ge1/2.
$$

Alternatively one can avoid induction altogether. The [Keller–Klein theorem, arXiv 2006.16834v4, p. 2, Theorem 1.2, equation (1)](https://arxiv.org/pdf/2006.16834v4#page=2) gives $\Pr(|W|\le s)\ge1/2$ directly on dividing $W$ by $s$.

For the twelve cutoffs in increasing order $s_1,\ldots,s_{12}$, the first is at least $1+x\ge\sqrt v$. The second is at least $v+1/2\ge\sqrt{2v}$. Indeed $t_2-L\ge1+x$, $t_3-L\ge v+1/2$, and all ten others are at least $3$ since $t_2-x\ge3+x$ and $t_4-L\ge t_2-L+2$. At least three are at least $5$, namely $t_2+L,t_3+L,t_4-x$. This gives $s_j\ge\sqrt{jv}$ for every $j$, using $v\le1$ for ranks 3 through 9 and 10 through 12. Consequently the number of cutoffs strictly below $Y$ is at most $(Y_+)^2/v$. Its expectation is at most $1/2$, as needed.

### Absorbing one tail

Suppose $v+x^2\ge1$. Write $r=c_2-1$, so

$$
\Delta=x+x^2+2r(1+x+r),\qquad
U-(L-1)=v-1+(c_1-1)^2+(c_2-1)^2\ge0.
$$

In particular $t_2-L\ge L-1$ and, for $w=\max(1,v)$, $U\ge x+w$. The central term $P_L$ absorbs part of the first tail, giving

$$
Q(t_2-L)-P_L\le Q(\max(t_2-L,L+1)).
$$

This uses the closed central interval, including any atom at $L-1$. After this replacement, subtract $x$ from each cutoff and use the variable $Y-x$. With $L\ge x+2$, the resulting cutoffs are bounded below, after matching terms, by the tuple

$$
\mathcal S(w)=\big(
\max(3,w), w+1/2,
w+2,w+2,w+5/2,w+5/2,2w+2,
w+4,w+9/2,2w+4,2w+4,2w+6
\big).
$$

Indeed the four shifts from $t_i-L$ have increments $0,2c_2,2c_1,2L$. Let $N_w(t)$ count entries of $\mathcal S(w)$ strictly below $t$. It suffices to prove

$$
\mathbb E N_w(Y-x)\le P_x .
$$

For $v\ge10$ this case is already covered by the given Theorem 3 for the original inequality. Thus it suffices to check $1\le w\le10$.

### A finite piecewise linear certificate

Set $H_l(t)=\mathbf1_{[-1,1]}(t)-N_{l/8}(t)$. On a box $l/8\le w\le u/8$, it suffices to have a nonnegative nondecreasing function $g$ such that for all $0<z-y\le2$,

$$
\frac u8\frac{g(z)-g(y)}{z-y}
\le \frac{z g(z)+H_l(z)+y g(y)+H_l(y)}{2}. \tag{S2}
$$

In fact, remove a sign of size $b_i>0$ from $Y$ to obtain $Y_i$. With $z_i=Y_i-x+b_i$ and $y_i=Y_i-x-b_i$, conditioning gives

$$
\mathbb E[Y g(Y-x)]
=\sum_i b_i^2\mathbb E\frac{g(z_i)-g(y_i)}{z_i-y_i}.
$$

Use (S2), $v\le u/8$, and nonnegativity of the secant slope. A uniform choice between the endpoints has the law of $Y-x$. Hence

$$
\mathbb E[Yg(Y-x)]\le\mathbb E[(Y-x)g(Y-x)+H_l(Y-x)].
$$

This implies $\mathbb E H_l(Y-x)\ge x\mathbb E g(Y-x)\ge0$, proving the claim since $N_w\le N_{l/8}$.

The accompanying integer verifier supplies 16 rows $(l,u,J,B,G)$ covering $1\le w\le10$. For each row let $M=10J$, index the list $G$ from $-J$ to $M$ by repeating the last numerator when needed, and put $g(i/J)=G_i/B$. Interpolate linearly and extend constantly on both exterior rays. In particular $g=0$ on $(-\infty,-1]$ and $10g(10)\ge12$.

For a grid cell $i$, from $i/J$ to $(i+1)/J$, use the lower bound $A_i/(JB)$ on $t g(t)+H_l(t)$ where

$$
A_i=iG_{i+\mathbf1_{i<0}}+JB\left(\mathbf1_{-J\le i<J}
-\#\{s\in\mathcal S(l/8):Js<i+1\}\right).
$$

This uses monotonicity, nonnegativity and the direction of the sign of $i$. The count includes repetitions. Assign grid points to the cell starting there. At $t=1$ this only decreases the central indicator for purposes of the bound. For the exterior left and right rays use indices $-J-1,M$ with bounds $A_{-J-1}=0$ and $A_M=MG_M-12JB$, respectively. When one point lies outside, project that point to the boundary of $[-1,10]$ for the secant computation, retaining its exterior bound. Projection can only increase a nonnegative secant slope. If both lie on the same closed exterior ray, including its endpoint, (S2) is immediate as the slope vanishes and both lower bounds are nonnegative.

For $y,z$ in adjacent or ordered cells $i\le j$ within two units, $j-i\le2J$ using the stated boundary convention. With the lower bounds substituted, multiply (S2) by $z-y$. The result is affine in $(y,z)$ throughout each cell rectangle clipped by $0\le z-y\le2$. It suffices to check its vertices. Grid alignment makes all these vertices rectangle corners, and coincident endpoints satisfy the multiplied inequality identically. The nontrivial tests for $a\in\{i,i+1\}$, $b\in\{j,j+1\}$ and $0<b-a\le2J$ are

$$
uJ^2(G_b-G_a)\le4(b-a)(A_i+A_j).
$$

Here $G$ is extended constantly outside its index range. The routine `check_n2` in `two.py` checks all 28,800 such integer inequalities and the coverage and monotonicity conditions. The search for candidate numerators used floating-point linear programming, but the supplied proof requires only integer arithmetic and the given Theorem 3 together with the induction hypothesis (or the Tomaszewski theorem).

**Conclusion of Tasks 1–3.** Sections 3–5 cover the three residual counts below three. The conditional polynomial estimate used by `zero.cpp` is proved in Section 6 without invoking the target. Combining these cases with the given Theorem 3 and Reduction (9) proves the result in Section 1. The proof of the $n=2$ case can use either of the two central estimates just given. In particular, the strong induction version has no external input beyond the hypotheses from the question.

## 6. Conditional Chebyshev certificates for (9)

### 6.1. Residual step ratio at most $3/10$

Assume $\sigma>0$. Write $Z=R/\sigma$, $s=h/\sigma$, $d=(a_1-a_2)/\sigma$, $c_*=\max_{i\ge3}|a_i|/\sigma$. The first certificate proves (9) whenever $c_*\le3/10$ and $s\ge3/10$, with no restriction on the two leaders beyond the ordering. The verifier for this section is `conditional.py`.

Rescaling the formulas from Section 2 by $h/\sigma$ gives the following four thresholds.

$$
s,\quad z=1/s+s(1-r)^2/2,\quad y=1/s+s(1+r)^2/2,\quad w=2/s+sr^2,\qquad r=d/s.
$$

We need the sum of the four two-sided strict tail probabilities of $Z$ to be at most one. For $s\ge2$ this follows from the second moment because all four thresholds are at least $s$. Otherwise cover $3/10\le s\le2$, $0\le r\le1$ by rectangles, plus a separate line at $r=1$ to represent all $r\ge1$ where the three expressions are increasing. On $s\in[l,u]$, $r\in[p,q]$ use the lower bounds

$$
l,\quad z_0=\max(l,1/u+l(1-q)^2/2),\quad
y_0=\max(z_0+2lp,1/u+l(1+p)^2/2),\quad
w_0=\max(y_0,2/u+lp^2).
$$

These remain valid for $r\ge1$ by using $p=q=1$. On the finite rectangles, $c_*\le (z-s)/2$ by ordering, so another upper bound for $c_*$ is $(1/l+l((1-p)^2/2-1))/2$. Skip nonpositive upper bounds since the variance is positive. Let $c$ be the smaller of this upper bound and $3/10$, rounded up to the next multiple of $1/1000$ and increased to $1/5$ if smaller. Use $c=3/10$ for the line.

**Characteristic-function bounds.** Write $u_i=|a_i|/\sigma$ for $i\ge3$ and $\phi(t)=\prod_i\cos(tu_i)$. Use $\omega=7/10$ and $t=j\omega$, $0\le j\le15$. For $tc<\pi/2$, setting $m=\lfloor1/c^2\rfloor$ gives

$$
\cos(tc)^m\cos\left(t\sqrt{1-mc^2}\right)\le\phi(t)\le e^{-t^2/2}.
$$

Indeed $x\mapsto\log\cos(t\sqrt x)$ is concave on $[0,c^2]$, by monotonicity of $\tan(y)/y$. Its sum at $x_i=u_i^2$ with $\sum x_i=1$ attains its minimum when at most one $x_i$ is interior. The upper bound follows by integrating $\tan y\ge y$.

For the other frequencies, $tu_i\le63/20<3\pi/2$. Let $I$ be the set of factors with $tu_i>\pi/2$, and $k=|I|$. We have $k\le44$ since $t^2\le(21/2)^2<45\pi^2/4$. The sign is $(-1)^k$ unless a factor is zero. Using $|\cos y|\le\exp(-\operatorname{dist}(y,\pi\mathbb Z)^2/2)$ gives

$$
|\phi(t)|\le \exp\left(-\frac{t^2+k\pi^2-2\pi t\min(kc,\sqrt k)}{2}\right),
$$

since $\sum_{i\in I}u_i\le\min(kc,\sqrt k)$. Maximize this upper bound separately for odd and even $k$ to enclose $\phi(t)$ from below and above. Including $k=45$ is harmless.

**Conditional polynomial test.** Cap each of the four threshold lower bounds $t_i$ at $4$. Round $\cos(\omega t_i)$ upward to $x_i$ using the degree-24 cosine partial sum and then a grid of spacing $10^{-6}$. For each certified rectangle the attached verifier supplies an integer vector $(C_j)_{j=0}^{15}$ such that

$$
P(x)=10^{-9}\sum_{j=0}^{15} C_j T_j(x)\ \ge\ \sum_{i=1}^4\mathbf 1_{x\le x_i},\qquad -1\le x\le1,
$$

where $T_j(\cos t)=\cos(jt)$. For $t_i<|Z|\le 2\pi/\omega-t_i$, $\cos(\omega Z)\le x_i$. Therefore the required tail sum is at most

$$
10^{-9}\sum_j C_j\phi(j\omega)+
2\sum_{i=1}^4\exp\left(-\tfrac12(2\pi/\omega-t_i)^2\right).
$$

Here the extra terms use $\mathbb E e^{tZ}\le e^{t^2/2}$, which follows from independence and $\cosh y\le e^{y^2/2}$. The verifier bounds this expression by

$$
\frac{999996059169648829}{10^{18}}<1
$$

on **113 certified rectangles and intervals**.

**How to verify.** The two starting regions are bisected along one coordinate at each split, keeping both halves. The stored list has one entry per nonempty visited region, either a split marker or an integer coefficient vector. The code verifies that the tree finishes and consumes the entire list. On each interval between successive values in $1,x_1,x_2,x_3,x_4,-1$ the code subtracts the required integer from $P$ and checks nonnegative Bernstein coefficients on that interval or on its two recursively bisected halves. For $\sum_i p_i u^i$ on $0\le u\le1$, the degree-15 Bernstein coefficients are $\sum_{i=0}^j p_i\binom ji/\binom{15}i$. Their minimum bounds the polynomial from below since the basis functions are nonnegative and sum to one. Pairwise averaging of successive coefficients yields the coefficients of the two halves by the binomial theorem. Repeated cuts are safe because the closed interval on the smaller-$x$ side imposes all coincident jumps.

The code uses the alternating series at $\pi/4=\arctan(1/2)+\arctan(1/3)$ to certify bounds on $\pi$ of width $10^{-10}$. It uses cosine partial sums of degrees 22 and 6 from below and 24 from above. For $e^{-x}$ it rounds $\min(x,25)$ downward when $x>0$ and takes the reciprocal of the exponential sum through degree 39, rounded upward. All certificate checks use integers or fractions. Floating-point linear programming was used only to discover the candidate vectors.

### 6.2. Extending the conditional certificate to $347/1000$

The verifier `conditional_extension.py` certifies (9) under

$$
  3/10<c_*\le347/1000,\qquad s\ge7/20 .
$$

Together with the preceding certificate this covers all $c_*\le347/1000$ for $s\ge7/20$. For $s<7/20$ and $n\le2$ one has

$$
  v\ \ge\ \frac{1-n c_*^2}{s^2}
  > \frac{1-2(347/1000)^2}{(7/20)^2}>6.
$$

Use the same rectangle subdivision and Bernstein test with $\omega=151/200$ and degree 15. In the previous formula for $z_0$, replace the first argument of the maximum by $l+3/5$, and for $w_0$ replace it by $y_0+3/5$. Indeed $z-s=w-y=2a_2/\sigma\ge2c_*>3/5$. Skip upper bounds for $c_*$ at most $3/10$, and round the other bounds up in $\{310,320,330,340,347\}/1000$, using $347/1000$ on the separate line.

**Keeping the same set of large steps across frequencies.** Put $t_*=15\omega,\ \delta=\pi/(2t_*)$, $I=\{i:u_i>\delta\}$, $k=|I|$, $D=\sum_{i\in I}u_i$. There are at most 52 such indices by $53\delta^2>1$. At $t=j\omega$, let $J=\{i:tu_i>\pi/2\}$ and $q=|J|$. We have $J\subseteq I$ and $tc<3\pi/2$. The previous signed upper bound on magnitude applies with any upper bound $U$ on $\sum_{i\in J}u_i$, giving

$$
 |\phi(t)|\le \exp(-(t^2+q\pi^2-2\pi tU)/2).
$$

The first row of simultaneous moment intervals covers $k=0$, $k>16$, or $D\le\sqrt{k}-35/1000$. At $tc<\pi/2$ the original low-frequency bounds apply. At the other frequencies use

$$
 U=\min\left(qc,\begin{cases}
 \max\big(\sqrt q-35/1000,\sqrt{q(1-\delta^2)}\big)&q\le16,\\
 \sqrt q&q>16.
 \end{cases}\right)
$$

For $q<k$, at least one omitted step has square greater than $\delta^2$, which proves the second bound inside the maximum. For $q=k\le16$ the gap assumption proves the first bound, with $q=0$ immediate. Enclose the signed result by even and odd maxima as before. This row's high-frequency rule remains valid for any $D$ when $q<k$.

For each $1\le k\le16$ cover the remaining $D$'s by intervals $[S,T]$ obtained by intersecting $[\sqrt k-(f+1)/1000,\sqrt k-f/1000]$ with $(-\infty,kc]$, for $0\le f<35$. Use one simultaneous row per interval. Let

$$
 \mu=D/k,\qquad V=1-D^2/k,\qquad G=\sqrt{1-S^2/k}.
$$

Since

$$
 \sum_{i\in I}(u_i-\mu)^2+\sum_{i\notin I}u_i^2=V,
$$

all $i\in I$ lie in the step interval $[m_0,m_1]=[\max(S/k-G,\delta),\min(T/k+G,c)]$, and all other steps are at most $\min(G,\delta)$.

If $t[m_0,m_1]$ lies entirely below $\pi/2$ or entirely above it, take a positive lower bound $b$ on $|\cos|$ there and on $[0,t\min(G,\delta)]$ by checking endpoints. On those intervals $g(x)=\log|\cos x|$ satisfies $-1/b^2\le g''(x)\le-1$. Expand at $t\mu$ for $i\in I$ and at 0 for the others. The first-order terms sum to zero. Hence

$$
 |\cos(t\mu)|^k e^{-t^2 V/(2b^2)}
 \le|\phi(t)|\le
 |\cos(t\mu)|^k e^{-t^2 V/2}.
$$

The sign is positive below $\pi/2$, and $(-1)^k$ above it. Enclose each factor using $\mu\in[S/k,T/k]$ and $0\le V\in[1-T^2/k,1-S^2/k]$, checking for a cosine extremum at $\pi$.

If this test is unavailable, at high frequencies use the first row's rule for $q<k$ and also include $q=k$ with $U=T$. At low frequencies the original lower bound applies, with the sharpened upper bound

$$
 \phi(t)\le\cos(tS/k)^k e^{-t^2(1-S^2/k)/2}.
$$

Indeed Taylor's upper estimate still applies for $tc<\pi/2$, and its logarithm as a function of $D$ has derivative $-t\tan(tD/k)+t^2D/k\le0$.

**Exact verification.** Each rectangle uses one polynomial checked against every simultaneous row, maximizing the upper bound only after combining all 16 terms within a row. The extra alias terms are unchanged in form. For the 120 certified regions the largest upper bound on the sum of four tails is

$$
 999995276479364489/10^{18}<1.
$$

The supplemental verifier uses the previous outward rounding, with square roots enclosed by adjacent $10^{-9}$ grid points via integer square root. The lower exponential estimate is zero for $x\ge20$, and otherwise uses $(1-x/2^{30})^{2^{30}}\le e^{-x}$ with downward rounding to multiples of $10^{-18}$ at every squaring. When the lower bound on a known nonnegative exponent is negative, it is replaced by zero. The cosine bounds used for the simultaneous rows round arguments on $[0,3]$ outward by monotonicity and then use the same alternating series. The verifier runs with the Python standard library.

This is a direct conditional calculation for the slice needed by Section 3. If $s<7/20$ and $n\le2$, the displayed lower bound $v>6$ at the start of Section 6.2 instead puts the vector in the large-variance part of Sections 3–5. There is no circular reliance on those cases for either polynomial certificate.

## 7. Independent global certificate up to $a_{\max}=119\sqrt2/400$

The one-sided strict tail is **strictly smaller than $1/8$** throughout the range $a_{\max}^2\le14161/80000$. This proof is independent of (9) and Theorem 3. An extra argument is needed near eight equal terms. At exactly eight equal terms, continuity forces every continuous minorant of the closed central interval to be nonpositive at its endpoints, and the open central probability is $(70+2\cdot56)/256=182/256<3/4$.

Put $b_i=\sqrt8 |a_i|$, $Y=\sum b_i\varepsilon_i$. Thus $0\le b_i\le C=119/100$, $\sum b_i^2=8$ and the one-sided threshold is 4. Split at $H=1/2$. Let $q$ count the terms $b_i\ge H$, and let $p$ be the sum of squares of the other terms. For $q>0$, let $\mu$ be the mean of the large terms and $V=\sum_{\rm large}(b_i-\mu)^2$. Set $V=0$ if $q=0$.

For $q=8$ with $p+V\le1/2$, the following argument works even without the coefficient cap.

### 7.1. A neighborhood of the equal eight-term sum

Suppose $\sum_i a_i^2=1$ and the sign sum has eight nonnegative coefficients satisfying

$$
\frac{1}{\sqrt8}\sum_{i=1}^8 a_i\ge \sqrt{15/16}.
$$

Then the one-sided strict tail probability at $\sqrt2$ is **strictly below $1/8$**. Zeros can be appended and signs absorbed into the random signs.

Scale all coefficients by $\sqrt8$ and write $b_i=\sqrt8a_i$ for the first eight. Let $W$ be the independent remaining sum in this scale, of variance $p$. Put

$$
\mu=\tfrac18\sum_{i=1}^8 b_i,\quad d_i=b_i-\mu,\quad S_j=\sum_{i=1}^8 d_i^j,\quad D=S_2,\quad P=p+D=8(1-\mu^2)\le\tfrac12 .
$$

For a negative-sign set $A\subseteq\{1,\ldots,8\}$ of size $k$, the tested event is

$$
(8-2k)\mu-2\sum_{i\in A}d_i+W>4.
$$

We bound the sum over the $256$ sets of the probabilities with respect to $W$.

* The sets with $k=0,1$ contribute at most $9$.
* For $k=2$, partition the eight indices into four disjoint pairs. The four numbers $s_A=4\mu-4-2\sum_{i\in A}d_i$ sum to $16(\mu-1)\le0$. Conditional on $|W|=w$, symmetry gives each pair score $(\mathbf1_{s_A>w}+\mathbf1_{s_A>-w})/2$, also valid for $w=0$. If at most two numbers exceed $w$, the total is at most $3$. If three exceed $w$, the fourth is less than $-3w$, and the total is again at most $3$. Four cannot exceed $w$. Average over uniform random pairings, which include every pair with probability $1/7$. The $28$ pairs contribute at most $21$.
* For $k\ge4$, Cauchy–Schwarz applied to the centered indicator vector of $A$ gives $-2\sum_{i\in A}d_i\le 2\sqrt{k(1-k/8)D}\le\sqrt{8D}$. Since $\sqrt{8D}+\sqrt{24p}\le\sqrt{32P}\le4$, the event requires $W>\sqrt{24p}$. This is impossible when $p=0$. Otherwise $\mathbb E e^{tW}\le e^{t^2p/2}$ by $\cosh x\le e^{x^2/2}$, so each probability is at most $e^{-12}<1/4096$ by exponential Markov at $t=\sqrt{24/p}$.
* For $k=3$, choose $A$ uniformly among the $56$ triples, independently of $W$, and set $T=W-2\sum_{i\in A}d_i$. Then $\mathbb ET=0$ and

$$
\begin{aligned}
m=\mathbb ET^2&=p+15D/14,\\
\mathbb ET^3&=-5S_3/7,\\
\mathbb ET^4&\le 3p^2+6p(15D/14)+24D^2/7-18S_4/7.
\end{aligned}
$$

To verify these identities, set $q_1=3/8,\ q_2=3/28,\ q_3=1/56$, the probabilities that one, two or three specified distinct indices lie in $A$. For $V=\sum_{i\in A}d_i$, expanding powers and using $\sum_i d_i=0$ gives

$$
\begin{aligned}
\mathbb EV^2&=(q_1-q_2)D,\\
\mathbb EV^3&=(q_1-3q_2+2q_3)S_3,\\
\mathbb EV^4&=(q_1-7q_2+12q_3)S_4+(3q_2-6q_3)D^2 .
\end{aligned}
$$

In the fourth-moment expansion the mixed terms of type $d_i^2d_jd_l$ use $\sum_{j<l,\ j,l\ne i}d_jd_l=d_i^2-D/2$. Also $\mathbb EW^4\le 3p^2$ by expansion and symmetry.

By Cauchy–Schwarz, $|S_3|^2\le D(S_4-D^2/8)$ since $S_3=\sum_i d_i(d_i^2-D/8)$. Set $r=\sqrt{S_4-D^2/8}$. Completing the square gives

$$
-\frac{18}7r^2+\frac57\sqrt D\,r\le \frac{25}{504}D .
$$

Using $87/28\le3(15/14)^2$ and $m\le15P/14$ gives

$$
\mathbb E(T^2+T/2-m)^2
=\mathbb ET^4+\mathbb ET^3-m^2+m/4
\le2m^2+\tfrac14m+\tfrac{25}{504}D
\le \frac{2585}{3528}.
$$

On the tested event $T>4-2\mu\ge2+P/8$, using $\sqrt{1-P/8}\le1-P/16$. Thus

$$
T^2+T/2-m\ge 5+(9/16-15/14)P\ge1063/224 .
$$

The triple-layer probability is at most $(2585/3528)(224/1063)^2=330880/10169721<1/30$.

Summing the four bounds gives $9+21+56/30+163/4096<32$. Division by $256$ proves the result.

### 7.2. Polynomial certificate elsewhere

The accompanying Python verifier uses 60 rational polynomials $P(z)=10^{-9}\sum_{j=0}^{15} C_j T_j(z)$, with $T_j(\cos x)=\cos(jx)$. Put $\lambda=302/1000$, $u=3549/10000>\cos(4\lambda)$. For each polynomial it checks $P\le0$ on $[-1,u]$ and $P\le1$ on $[u,1]$. Specifically it divides each interval into 24 equal segments, substitutes $z=A+wx$ on each segment, and uses the degree-15 Bernstein coefficients

$$
\beta_i=\sum_{\ell\le i}[x^\ell]P(A+wx)\binom i\ell/\binom{15}\ell.
$$

The formula follows by the binomial theorem, and the Bernstein basis is nonnegative and sums to one on $[0,1]$. For every admissible parameter box the code finds a polynomial satisfying

$$
\mathbb E P(\cos(\lambda Y))>75001/100000.
$$

A positive value of the polynomial requires either $|Y|<4$ or $|Y|>2\pi/\lambda-4>16$. The latter event has probability at most $2e^{-16}<1/100000$, by the same exponential bound with variance 8. Thus $\Pr(|Y|\le4)>3/4$.

### 7.3. Coverage and characteristic-function bounds

The verifier bisects the longer side of boxes in $(p,V)$, starting for each $0\le q\le32$ with

$$
\max(0,8-qC^2)\le p\le8-qH^2,\qquad 0\le V\le q(C-H)^2/4,
$$

discarding boxes lying strictly below $p+V=1/2$ for $q=8$, and using $V=0$ for $q\le1$. For $q>0$,

$$
q\mu^2=8-p-V,\qquad (C+H)q\mu\ge8-p+qCH.
$$

The second relation follows by summing $(C-b_i)(b_i-H)\ge0$, and implies $V\le q(C-\mu)(\mu-H)\le q(C-H)^2/4$. The interval $[a,b]$ for $\mu$ and the common interval $[m,M]$ for the large terms are tightened using these relations,

$$
|b_i-\mu|\le\sqrt{(q-1)V/q},\quad b_i\ge q\mu-(q-1)C,\quad
8-p-(q-1)C^2\le b_i^2\le 8-p-(q-1)H^2.
$$

The first bound uses Cauchy–Schwarz on the centered vector against the centered coordinate vector. A further feasibility check is $V\le q(q-1)(C-\mu)^2$. It follows from

$$
V+q(C-\mu)^2=\sum_{\rm large}(C-b_i)^2\le\left(\sum_{\rm large}(C-b_i)\right)^2=q^2(C-\mu)^2.
$$

Inconsistent boxes are discarded.

For $t=j\lambda$, the characteristic function is $\phi_j=\prod_i\cos(tb_i)$. Enclose the products over the small and large groups separately and multiply intervals. In a group of squared norm $E$, let $r$ count the angles at least $\pi/2$. First consider the case in which all angles are below $3\pi/2$. The sign is $(-1)^r$ unless the product is zero. With $B$ the sum of the selected $r$ coefficients, the squared distance of the angles to $\pi\mathbb Z$ totals

$$
L=t^2 E+r\pi^2-2\pi tB.
$$

The absolute product is at most $e^{-L/2}$ since $\cos x\le e^{-x^2/2}$ on $[0,\pi/2]$, by $\tan x\ge x$.

For small terms let $m_0=\min(H,\sqrt{p_{\rm upper}})$. We have $B\le\min(rm_0,\sqrt{rp})$ and $r\le4t^2p/\pi^2$. An independent absolute upper bound is $\exp[-p\min(t,\pi/m_0-t)^2/2]$, since every angle's distance from $\pi\mathbb Z$ is at least its coefficient times that minimum. The code rounds $m_0$ upward before capping at $H$, avoiding division by zero. When $tm_0\le\pi/2$, the small product is also bounded below by

$$
\cos(tH)^k\cos(t\sqrt{p_{\rm upper}-kH^2}),\qquad k=\lfloor p_{\rm upper}/H^2\rfloor,
$$

omitting the first factor when $k=0$. Indeed $x\mapsto\log\cos(t\sqrt x)$ is decreasing and concave on the relevant positive lobe, since $\tan y/y$ is increasing there. Filling squared coefficients to their cap minimizes the product at fixed total, and increasing the total can only decrease this minimum. Endpoint zeros follow by continuity.

For the large group with $0<r<q$, use

$$
 B\le\min\big(rM,\ q\mu-(q-r)m,\ \sqrt{r(8-p-(q-r)m^2)},\ r\mu+\sqrt{r(q-r)V/q}\big).
$$

The last estimate applies Cauchy–Schwarz to the centered indicator vector of the subset. For $r=0$ use $L=t^2(8-p)$, and for $r=q$ use $L=q(t\mu-\pi)^2+t^2V$. Whenever $r<q$ is possible, the $q-r$ first-lobe factors also give the absolute upper bound

$$
\cos(tm)^{q-r}\exp[-\max(0,L-(q-r)(tm)^2)/2],
$$

because $\cos(x)e^{x^2/2}$ decreases on $[0,\pi/2]$.

If the large angle range can reach $3\pi/2$, then all large angles exceed $\pi/2$ and are below $2\pi$, as verified in the code. In addition to the preceding bound for no crossings, consider $s\ge1$ terms at or above $3\pi/2$. The sign is then $(-1)^{q+s}$ unless the product is zero. Put $L_\pi=q(t\mu-\pi)^2+t^2V$. The $s$ crossing factors have absolute values at most $|\cos(tM)|$, and removing them reduces the sum of squared distances to $\pi$ by at most $s(tM-\pi)^2$. Thus use

$$
 |\cos(tM)|^s\exp[-\max(0,L_\pi-s(tM-\pi)^2)/2].
$$

Finally, when all large factors lie in a single lobe, put $g(x)=\log|\cos(tx)|$. Its second derivative is $-t^2/\cos^2(tx)$. Taylor expansion about $\mu$ with integral remainder cancels the linear terms on summation. For $J=1$ or $16$, let $u_i$ be a positive lower bound on $|\cos(tx)|$ on

$$
 [(1-i/J)a+(i/J)m,\ (1-i/J)b+(i/J)M].
$$

Endpoint absolute values suffice. This interval contains every $\mu+s(b_j-\mu)$ for $(i-1)/J\le s\le i/J$. Therefore the large absolute product is at least

$$
 \min_{x\in\{a,b\}}|\cos(tx)|^q
 \exp\!\left(-\frac{t^2 V}{2J^2}\sum_{i=1}^J\frac{2(J-i)+1}{u_i^2}\right).
$$

This uses $\int_{(i-1)/J}^{i/J}(1-s)\,ds=(2(J-i)+1)/(2J^2)$. If an endpoint bound vanishes, use zero. A box is accepted when the lower sum of the signed polynomial coefficients times the corresponding intervals for $\phi_j$ clears the stated cutoff.

### 7.4. Exact arithmetic

All decisions use integers or fractions. Fixed-point values have denominator $D=10^{16}$, with directed rounding and integer square roots. The identity $\pi/4=\arctan(1/2)+\arctan(1/3)$ supplies alternating-series bounds. For $x\ge0$, the exponential routines use

$$
(1-x/N)_+^N\le e^{-x}\le(1+x/N)^{-N},\qquad N=2^{20}.
$$

For $\cos\sqrt x$, the code rounds $x$ down, incurring at most $1/D$ error, and uses Taylor terms through $x^{16}/32!$. Since $x\le30$, the successive absolute term errors in units of $1/D$ are bounded by $e_0=0$, $e_i=1+30e_{i-1}/((2i)(2i-1))$. The verifier checks $1+\sum_{i=1}^{16}e_i+D30^{17}/34!<5000$, covering the alternating remainder as well. Running `global_bound.py` with Python 3 checks 60 polynomials and examines 5805 boxes, discarding 469 and accepting 2450 leaves.

Thus the obstruction at $1/\sqrt8$ applies to a proof by continuous minorants alone. The additional counting and moment argument is what lets this certificate pass that value. The rational comparison $80000\,a_{\max}^2\le14161$ is sufficient throughout. No maximality claim is made for this particular combination of estimates.

## 8. Verification record

| File | Mathematical check | Recorded result |
|---|---|---|
| `conditional.py` | Degree-15 upper bounds for the four tails | 113 certified regions |
| `conditional_extension.py` | Simultaneous characteristic-function bounds | 120 certified regions |
| `zero.cpp` | Adaptive covering, counts, second moments and (S) | 175,834 visits, 816,860,953 corner checks |
| `one.py` | Shifted sign-flip certificates | 84 rectangles, 1,034,734 comparisons |
| `two.py` | Shifted sign-flip certificates after absorbing a tail | 16 intervals, 28,800 comparisons |
| `global_bound.py` | Independent global degree-15 certificate | 60 polynomials, 2,450 accepted leaves |

The scripts verify the inequalities directly. Candidate selection in the exploratory work used numerical optimization, whose output enters the proof only as explicit integers checked again with exact arithmetic. None of the proof tests use numerical tolerances. The archive additionally contains the launcher and the recorded output of a complete run.
