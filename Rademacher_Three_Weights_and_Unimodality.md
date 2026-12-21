# The strict Rademacher tail with three integer weights and with a unimodal residual

**21 December 2026 · Proof with an exact finite certificate**

## Results

1. For three integer weights and $k$ unit signs, the one-sided strict tail above $\sqrt2$ is at most $1/8$. Write $c=K_3$ and $s=\sqrt2N-K_1-K_2$. Equality holds precisely when
   $$
   s<\operatorname{dist}(c,\{-k,-k+2,\ldots,k\}).
   $$
2. The proposed inequality for arbitrary symmetric unimodal laws fails on a lattice. Its left side also needs a correction to give the desired reduction. The corrected inequality holds for continuous centered uniform mixtures and for every Rademacher residual unimodal on a single equally spaced lattice, provided the two conditioned coefficients are the two largest.
3. Two signs suffice to obstruct a common lattice mixture. Three suffice to violate unimodality even if one ignores gaps and examines only the ordered masses.

The finite parts below are reproducible with the accompanying Python 3.8+ program **verify_rademacher.py**. All comparisons use integers or rational numbers. The proof uses the given uniform-mixture representation of the walk.

## A common estimate for uniform mixtures

Use units in which the grid is $p+2\mathbb Z$, $p\in\{0,1\}$. A centered uniform component has support $\{-m,-m+2,\ldots,m\}$ with $m\equiv p\pmod2$. Write $W=m+1$. If the mixture has variance $K$, then
$$
\mathbb E W^2=3K+1=3L^2,\qquad L=\sqrt{K+1/3}.
$$
Indeed, each component has second moment $(W^2-1)/3$. For $t\ge0$, set
$$
\ell(t)=1+p+2\left\lfloor\frac{t-p}{2}\right\rfloor.
$$
Then $\ell(t)\ge0$, $\ell(t)>t-1$ and, by counting points,
$$
2\Pr(U_m>t)=(1-\ell(t)/W)_+.
$$
Here $x_+=\max(x,0)$. For continuous mixtures of uniforms on $[-W,W]$ take $\ell(t)=t$ and $L=\sqrt K$. At $W=0$ the conditional strict tail at a nonnegative threshold is zero.

Assume $L>0$. For ordered nonnegative thresholds $z_1,\dots,z_n$, put $P_j=\sum_{i=1}^j\ell(z_i)$ and $P_0=0$. To prove that the sum of their one-sided tails is less than $r/2$, it suffices to find $0<u\le r$ such that, whenever $j-r+u>0$,
$$
\frac{P_j}{L}>\frac{2}{3}\frac{(j-r+u)^{3/2}}{\sqrt u}. \tag{1}
$$
In fact, for $W>0$,
$$
\sum_i (1-\ell(z_i)/W)_+
=\max_{0\le j\le n}\left(j-\frac{P_j}{W}\right)
<r-u+\frac{uW^2}{3L^2}.
$$
For each $j$, multiply the desired inequality by $W$ and maximize $(j-r+u)W-uW^3/(3L^2)$. Its maximum on $W\ge0$ is $L$ times the right side of (1) for a positive linear coefficient. Otherwise the cubic is strictly negative at $W>0$. Taking expectations proves the claim. A continuous mixture with an atom at zero still gives strictness if $K>0$ and all thresholds are positive.

### Checking the numerical constants

Take $\beta,n_0,\eta>0$ and $\lambda\ge0$. Let $D=s/L>0$, $u=\min(U,\beta D^2)$, $0<U\le r$. Suppose $j>r$ and
$$
P_j>V_j-\lambda j,\qquad V_j=A_js+B_jK/s.
$$
Here $A_j,B_j>0$. Write $A=A_j$, $B=B_j$ in this paragraph. If $\sqrt K\ge n_0$ and $1\ge K/L^2\ge\rho>0$, the three sufficient numerical tests are
$$
\begin{aligned}
\left(1-\frac{\lambda j}{2n_0\sqrt{AB}}\right)\rho&>\eta,\\
9\eta^2\beta B^2&\ge4(j-r)^3,\\
9\eta^2 UAB&\ge(j-r+U)^3.
\end{aligned}\tag{2}
$$
Indeed $V_j\ge2\sqrt{ABK}$, so the first test gives $P_j/L>\eta(AD+B/D)$. When $u=U$, use $AD+B/D\ge2\sqrt{AB}$ and the last test. When $u=\beta D^2\le U$, it suffices to show
$$
\eta(Au/\sqrt\beta+B\sqrt\beta)\ge \tfrac23(j-r+u)^{3/2}.
$$
The left side is affine in $u$ and the right side is convex. The middle test gives the endpoint $0$ and the last test gives $U$ by the same arithmetic–geometric mean inequality.

For the lattice tables below use $\rho=1200/1201$, valid for $K\ge400$. All three tests can be checked by substitution. The program checks all 21 rows as well. To test the first line with $f=\lambda j/(2n_0\sqrt{AB})$, it checks $f^2<1$, $y=1+f^2-\eta^2/\rho^2>0$ and $y^2>4f^2$. These are rational tests.

## 1. Three integer weights

Put $a=K_1$, $b=K_2$, $c=K_3$, $p_0=a+b$, $e=a-b$ and
$$
V=k+c^2,\quad H=\sqrt2N=\sqrt{p_0^2+e^2+2V},\quad
s=H-p_0>0,\quad d=s-c.
$$
Let $Q(t)=\Pr(S>t)$. The ordered thresholds are
$$
d,\quad s+c,\quad H-e-c,\quad H-|e-c|,\quad
H+|e-c|,\quad H+e+c,\quad H+p_0-c,\quad H+p_0+c.
$$
Indeed they arise from the four centers $s,H-e,H+e,H+p_0$ with shifts $\pm c$. The order uses $a\ge b\ge c$. The target is $\sum_i Q(t_i)\le1$, since conditioning gives a factor $1/8$.

Only $t_1=d$ can be negative. This occurs exactly when $e^2+c^2+2k<2p_0 c$. In particular, when $a>b+c$, the threshold for the signs $(+,-,-)$ is $H-a+b+c>0$.

The threshold identities used below follow from $H=(s^2+e^2+2V)/(2s)$. They give
$$
\begin{aligned}
H-e&=s+2b=V/s+(e-s)^2/(2s),\\
H+e&=V/s+(e+s)^2/(2s)\ge V/s+s/2,\\
H+p_0&=(e^2+2V)/s\ge2V/s.
\end{aligned}\tag{3}
$$
Thus all identities are in terms of $s=d+c$ and the weights. In particular $t_3\ge\max(s+c,V/s-c)$.

### Equality and elementary cases

The first two tails satisfy the exact identity
$$
Q(s-c)+Q(s+c)=1-\Pr(c-s\le S\le c+s). \tag{4}
$$
Both endpoints in the central interval are included. If $s+c\ge k$, all tails after the first vanish, so equality is equivalent to $c-s>k$. If $s<1$, then $t_3\ge V/s-c>k$ since $c^2\ge c$. Equality is again exactly the absence of a walk point in the closed interval of (4).

It remains to show **strict** inequality for
$$
s\ge1,\qquad s+c<k. \tag{5}
$$
The interval then contains a walk point, since its length is at least two and its center is in $[0,k]$. Consequently the complete equality condition will be
$$
\boxed{\quad c>k,\ s<c-k\qquad\text{or}\qquad c\le k,\ c+k\text{ odd},\ s<1.\quad} \tag{6}
$$
In the second alternative $s<1$ is equivalent to $e^2+2(c^2+k)\le2p_0$ by squaring and using integrality. For $k=0$, (6) means $a+b+c>\sqrt{2(a^2+b^2+c^2)}$, which includes $(1,1,1)$. For example, $(a,b,c,k)=(4,4,1,2)$ belongs to the second alternative.

### Finite proof under (5) for $k\le440$

Let $q=\lfloor s\rfloor$ and $z=q+1$. Thus $1\le c<k$ and $1\le q<k-c$. Define
$$
u_0=\max(q+c,\lfloor V/z\rfloor-c),\quad
v_0=\max(u_0,\lfloor(2V+z^2)/(2z)\rfloor-c),\quad
w_0=\max(v_0,\lfloor2V/z\rfloor-c).
$$
These are lower bounds for $H-e-c,H+e-c,H+p_0-c$, respectively. For the middle bound use (3) and the fact that $V/x+x/2$ is nonincreasing up to $\sqrt{2V}$. If $z^2>2V$, the proposed extra term is smaller than $z-c\le q+c$, so it is redundant. The other bounds follow directly from (3) and ordering.

Let $T(t)=\sum_{i=0}^{\lfloor(k-t-1)/2\rfloor}\binom{k}{i}$ for integer $t$ in the range used here, interpreting an empty sum as zero. This counts exactly the assignments with $S>t$, since $S=k-2i$. The subtraction of one enforces strictness. The sum of the eight probabilities is at most
$$
2^{-k}\sum_{x\in(q-c,u_0,v_0,w_0)}(T(x)+T(x+2c)),
$$
where repeated terms are counted. The following exhaustive check returned **14,100,680** and raised no exception. No bound on $a$ or $b$ is needed.

~~~python
from math import comb
count = 0
for k in range(1, 441):
    P = [0]
    for i in range(k+1):
        P.append(P[-1] + comb(k, i))
    def T(t):
        return P[max(0, (k-t+1)//2)]
    for c in range(1, k):
        V = k+c*c
        for q in range(1, k-c):
            z = q+1
            u = max(q+c, V//z-c)
            v = max(u, (2*V+z*z)//(2*z)-c)
            w = max(v, 2*V//z-c)
            if sum(T(x)+T(x+2*c) for x in (q-c,u,v,w)) >= 2**k:
                raise ArithmeticError((k,c,q))
            count += 1
print(count)
~~~

### Large walks with $d\ge0$

Take $K=k\ge441$, $L=\sqrt{k+1/3}$, $D=s/L$. We use (1) with $r=2$ and
$$
u=\min(U,2D^2),\qquad
U=\begin{cases}2&c\le3s/7,\\1&c>3s/7.\end{cases}
$$
For $j=1$ a check is needed only if $u>1$. Then $s>L/\sqrt2>14$, and $\ell(d)>d-1\ge4s/7-1>s/2$. The required right side of (1) times $L$ is at most $\sqrt2\,s/3<s/2$, since $u-1\le u/2$ and $u\le2D$.

For $j=2$ we have $P_2>2s-2$ and $P_2\ge2$ since $s+c\ge2$. If $s\ge3$, use $2s-2\ge4s/3\ge2uL/3$. If $s<3$, then $2uL/3\le4s^2/(3L)<2$.

For $j\ge3$ let $T_j=\sum_{i=1}^j t_i$. The two right columns give $(A_j,B_j)$ with $T_j\ge A_js+B_jk/s$.

| $j$ | $T_j$ | $U=2$ | $U=1$ |
|---|---|---|---|
| 3 | $2s+H-e-c$ | $(7/4,1)$ | $(7/4,1)$ |
| 4 | $2s+2H-2\max(e,c)$ | $(2,2)$ | $(2,2)$ |
| 5 | $2s+3H-e-c$ | $(13/4,3)$ | $(13/4,3)$ |
| 6 | $2s+4H$ | $(4,4)$ | $(4,4)$ |
| 7 | $s+6H-c$ | $(95/24,6)$ | $(9/2,6)$ |
| 8 | $8H$ | $(4,8)$ | $(27/5,8)$ |

For row 3 use $c^2/s-c\ge-s/4$. In row 4 both $H-e$ and $H-c$ are at least $k/s$. In row 5 use $3e^2/(2s)-e\ge-s/6$ and $3c^2/s-c\ge-s/12$. Row 6 follows from the formula for $H$. For rows 7 and 8, writing $v=c/s$, the coefficients of $s$ after dropping the $e^2$ terms are $4+6v^2-v$ and $4+8v^2$. Their unrestricted minima are $95/24$ and $4$. For $v>3/7$ the stated improved lower bounds follow by evaluating at $3/7$ and using monotonicity.

Now $P_j>T_j-j$. The table satisfies (2) with
$$
(r,\beta,\eta^2,\lambda,n_0)=(2,2,8/9,1,21).
$$
For instance, the last two tests reduce to $4B_j^2\ge(j-2)^3$ and $8UA_jB_j\ge(j-2+U)^3$. Thus (1) proves the desired strict bound.

### Large walks with $d<0$

Keep $K=k\ge441$, $L=\sqrt{k+1/3}$ and $D=s/L$. Here $x=c-s>0$ and $Q(d)=1-\Pr(S\ge x)$. We need the remaining seven tails to sum to less than $\Pr(S\ge x)$, which is positive by (5).

A direct quadratic majorant for the original eight tails need not exist. For example, take $a=b=c=8$, $k=20$. Then $H=\sqrt{424}\in(20,21)$. The sum of the eight conditional tails equals $1$ for the component $m=0$ and $(12+3\cdot4)/21=24/21$ for $m=20$. Both components have positive mixture weight. Since $1<3k+1<441$, any affine majorant in $W^2$ has value strictly greater than $1$ at $3k+1$. We first translate the conditional right tail using the binomial mass ratios.

Let $p=k\bmod2$, and let $y$ be the smallest support point at least $x$. Then $p\le y<x+2$. The law of $S-y$ given $S\ge y$ is stochastically dominated by that of $S-p$ given $S\ge p$. Indeed, with $p_z=\Pr(S=z)$ the ratio
$$
p_{z+2}/p_z=(k-z)/(k+z+2)
$$
decreases with $z$. Thus $p_{y+2i}/p_{p+2i}$ is nonincreasing in $i\ge0$ wherever the denominator is positive, extending the numerator by zeros. The same is true after normalization. The average of this normalized ratio under the second law is one, and its average over any upper tail is at most one. This proves the dominance. For $v\ge2$ it follows that
$$
\frac{Q(x+v)}{\Pr(S\ge x)}
\le\frac{Q(v-2+p)}{\Pr(S\ge p)}. \tag{7}
$$
Indeed $S>x+v$ implies $S-y>v-2$ because $y<x+2$.

Set $M=\max(2s,k/s)$. By (3),
$$
t_3-x\ge\max\bigl(2s,(k+x^2)/s\bigr)\ge M.
$$
The differences from $t_3$ of the six thresholds beginning at $t_3$, as a multiset, are $0,2e,2c,2e+2c,2a,2a+2c$. Since $a\ge c>s$, the seven thresholds starting at $t_2$ are bounded from below, after subtracting $x$ and matching terms, by
$$
(v_i)=(2s,M,M,M+2s,M+2s,M+2s,M+4s).
$$
Because $\Pr(S\ge p)\ge1/2$, (7) shows that it suffices to prove $\sum_iQ(v_i-2+p)<1/2$.

Use (1) with $r=1$, $U=1$, $\beta=4$, $u=\min(1,4D^2)$. These translated thresholds are nonnegative and $\ell(v_i-2+p)>v_i-3$. For $j=1$ the rounded length is $p+2\lfloor s\rfloor-1\ge1$. We need it to exceed $2uL/3$.

- If $1\le s\le2$, then $2uL/3\le8s^2/63<1$.
- On $[2,5]$, $2s-3>8s^2/63$ by concavity of the difference and its positive endpoint values.
- For $s\ge5$, $2s-3\ge4s/3\ge2uL/3$ because $u\le2D$.

For $j=2,\ldots,7$, summing the $v_i$ and using $M\ge k/s$ gives $P_j>A_js+B_jk/s-3j$ with the ordered pairs given by
$$
(2,1),\ (2,2),\ (4,3),\ (6,4),\ (8,5),\ (12,6).
$$
These satisfy (2) with $(r,\beta,U,\eta^2,\lambda,n_0)=(1,4,1,49/64,3,21)$. This proves the strict estimate by (1) and (7), completing Task 1 including (6).

## 2. The four-threshold reduction

In this section we reset notation. Let $a\ge b\ge0$, $a^2+b^2\le1$, $\sigma^2=1-a^2-b^2$, $h=\sqrt2-a-b>0$ and $d=a-b$. Let $R$ be independent of the two conditioned signs, symmetric and of variance $\sigma^2$. The ordered thresholds are
$$
t_1=h,\quad t_2=\sqrt2-d,\quad t_3=\sqrt2+d,\quad t_4=2\sqrt2-h.
$$
The useful constraints, valid also after common rescaling, are
$$
\begin{aligned}
t_2&=h+2b=\sigma^2/h+(d-h)^2/(2h),\\
t_3&=h+2a=\sigma^2/h+(d+h)^2/(2h),\\
t_4&=(d^2+2\sigma^2)/h.
\end{aligned}\tag{8}
$$
Write $q_i=\Pr(R>t_i)$. The desired strict-tail bound for $a\varepsilon_1+b\varepsilon_2+R$ is $\sum_i q_i\le1/2$. Equivalently,
$$
\underbrace{\Pr(|R|\le h)}_{1-2q_1}
\ \ge\ \sum_{i=2}^4\Pr(|R|>t_i). \tag{9}
$$
The question's displayed left side is $\Pr(R\le h)=1-q_1$. It gives a weaker inequality.

### A counterexample even to the weaker inequality

Take $a=b=1/\sqrt{2627}$ and let $\sqrt{2627}\,R$ be uniform on $\{-75,-45,-15,15,45,75\}$. This is one centered lattice uniform, hence also log-concave on its grid. Its unscaled second moment is
$$
(75^2+45^2+15^2)/3=2625,
$$
so the required normalized variance holds. Multiplying all thresholds by $\sqrt{2627}$ gives $\sqrt{5254}-2,\sqrt{5254},\sqrt{5254},\sqrt{5254}+2$. Because $72^2<5254<73^2$, every threshold lies strictly between $45$ and $75$ in those units. The proposed comparison is $5/6\ge3(1/3)=1$, which is false. Here the half-spacing of the residual is larger than $b$. The law tests precisely the assertion based only on unimodality and the second moment.

Even half-spacing at most $b$ does not suffice for (9) for an arbitrary law. In units before division by $\sqrt{30}$, take the two weights equal to one and use a residual with mass $3/10$ from an atom at zero and $7/10$ from the uniform on $\{-10,-8,\ldots,10\}$. The variance is $(7/10)\cdot40=28$. The four thresholds are $\sqrt{60}-2,\sqrt{60},\sqrt{60},\sqrt{60}+2$. Their one-sided tails sum to $(7/10)(3+2+2+1)/11=28/55>1/2$.

### Continuous and fine-lattice laws

The corrected inequality (9) holds for any continuous centered uniform mixture. It also holds on a common grid of spacing $2\delta$ if $0<\delta\le\min(h,\sigma/20)$. Variance zero is immediate. In the lattice case divide all quantities by $\delta$ and use $K=\sigma^2/\delta^2\ge400$, $s=h/\delta\ge1$. In the continuous case let $K=\sigma^2$, $s=h$, $L=\sqrt K$.

Use (1) with $r=1$, $u=\min(1,(s/L)^2)$. For $j=1$ the continuous length is $s>2uL/3$. On the grid, if $s\ge3$, then $\ell(s)>s-1\ge2s/3$. If $1\le s<3$, use $\ell(s)\ge1>2s^2/(3L)$. For $j=2,3,4$, (8) gives lower bounds $A_js+B_jK/s$ on the sums of the first $j$ thresholds with
$$
(A_j,B_j)=(1,1),\ (2,2),\ (2,4).
$$
In fact the last two sums are $s+2\sqrt2$ and $4\sqrt2$ in the original units, and $\sqrt2=(h^2+d^2+2\sigma^2)/(2h)$. On the lattice (2) holds with $(r,\beta,U,\eta^2,\lambda,n_0)=(1,1,1,8/9,1,20)$. In the continuous case there is no rounding loss, so $P_j/L\ge A_jD+B_j/D>\sqrt{8/9}(A_jD+B_j/D)$, and the same two endpoint tests apply. This proves (9).

### All Rademacher residuals unimodal on one common grid

Suppose the residual is an actual finite Rademacher sum with each coefficient of absolute value at most $b$, and its masses are unimodal on one centered grid of spacing $2\delta$. No smallness assumption on $\delta$ is needed here.

Divide by $\delta$. Flipping any one sign changes the sum by twice that coefficient, so all scaled residual weights are integers. Ignore zeros, change signs of weights as necessary, and write these integers as $w_i>0$. Put
$$
K=\sum_iw_i^2,\qquad M=\max_iw_i,\qquad s=h/\delta.
$$
The zero residual is immediate. Otherwise $b/\delta\ge M$, all support points have parity $K$ since $w_i^2\equiv w_i\pmod2$, and the support is in $[-K,K]$ since $\sum_i w_i\le K$.

If $s<1$, the second scaled threshold is at least $K/s>K$, so (9) holds. If $s\ge K$ all tails vanish. If $K\ge400$ and $s\ge1$, we have already proved (9). This leaves $1\le K<400$ and $1\le s<K$.

Let $m$ be the greatest integer at most $s$ of parity $K$ and $z=m+2$. Given a lower bound $B$ for $b/\delta$, define
$$
u_0=\max(m+2B,\lfloor K/z\rfloor),\quad
v_0=\max(u_0,\lfloor(2K+z^2)/(2z)\rfloor),\quad
w_0=\max(v_0,\lfloor2K/z\rfloor).
$$
The four scaled thresholds are bounded below by $(m,u_0,v_0,w_0)$, by (8) and the same decreasing-function argument as in Task 1. Here $B\ge1$ ensures $u_0\ge z$.

**If $M\ge3$**, take $B=3$. Write $C=3K+1$ and $E_i$ for the rounded lengths $\ell$ at the four integer lower bounds. For each pair $(K,m)$ the program finds an integer $v\in[0,24]$ satisfying
$$
24C\left[\sum_i(W-E_i)_+-W\right]\le vW(W^2-C) \tag{10}
$$
for every $W=1+(K\bmod2),3+(K\bmod2),\ldots,K+1$. These are all possible uniform components by the support and parity restrictions. Dividing by $24CW$ and taking expectations proves $2\sum q_i\le1$ since $\mathbb E W^2=C$.

The check considers $K=1,\ldots,399$ and $m=K\bmod2,K\bmod2+2,\ldots,K-2$. It intersects $[0,24]$ with each integer constraint $A\le vB'$ in (10), taking the ceiling $A/B'$ as a lower bound for $B'>0$ and the floor as an upper bound for $B'<0$. At $B'=0$ it checks $A\le0$. All **39,800** intersections were nonempty.

**If $M\le2$**, let $i$ count the ones and $j$ the twos, so $K=i+4j$, $W_0=i+2j$. Use $B=M$. Let $P_l$ be the coefficient of $x^l$ in $(1+x)^i(1+x^2)^j$. Then $P_l$ counts sign assignments of value $W_0-2l$. Set $C_r=\sum_{l<r}P_l$ for $r\ge0$. For each of the four lower bounds $t$, the exact number of assignments exceeding $t$ is
$$
C_{\max(0,\lfloor(W_0-t+1)/2\rfloor)}.
$$
The verifier forms the coefficients by adding shifted copies of the current coefficient array. It checks that twice the sum of the four counts is at most $2^{i+j}$, for $0\le j\le99$, $0\le i<400-4j$ and all the indicated $m$. All **2,676,500** comparisons passed. This finishes the corrected reduction for every fixed-grid unimodal Rademacher residual.

For the original vector, the excluded endpoint $h=0$ forces $a=b=1/\sqrt2$ and zero residual by equality in Cauchy–Schwarz. The strict tail there is zero. A single nonzero coefficient is also immediate.

### If the mesh restriction alone is intended in Task 2

For completeness, the *weaker* inequality as written does hold for every common-lattice unimodal law when its half-spacing $\delta$ is at most $b$. This distinguishes the two possible meanings of “two largest” in the absence of a residual sign representation.

Scale by $\delta$ as before, put $K=\sigma^2/\delta^2$, $s=h/\delta$ and allow $K$ to be real. We need $q_1+2q_2+2q_3+2q_4\le1$. For $K\ge400$ and $s\ge1$, the fine-lattice proof applies. For $K\ge400$ and $s<1$, the last three thresholds exceed $K$, and the left side is at most $1/2+3/K$ by symmetry and the second moment. For $K<400$, $s\ge40$, the bound is $7K/(2s^2)<1$ by the same argument.

For $K<400$, $s<40$, put $n=\lfloor K\rfloor$, $C=3n+4$ and take the greatest grid point $m\le s$, so $-1\le m\le39$ and $p=m\bmod2$. Use the preceding cutoffs with $K$ replaced by $n$, $B=1$ and $m+2B$ replaced by $\max(m,0)+2$. These are valid for the last three thresholds by (8), since $s>0$, $s<m+2$ and $b/\delta\ge1$. The first rounded length is $m+1$ even when $m=-1$. Denote the other three lengths at the cutoffs by $E_2,E_3,E_4$.

For every one of the **16,400** pairs $(n,m)$ the program verifies that some $v\in\{3,5,6\}$ satisfies
$$
3C\left[(W-m-1)_++2\sum_{i=2}^4(W-E_i)_+\right]
\le W\bigl(6C+v(W^2-C)\bigr)
$$
for $W=1+p,3+p,\ldots$ below $100$. For $W\ge100$ this follows from $C\le1201$ and $6+3(10000/1201-1)>21$, since the bracket is at most $7W$. Dividing by $6CW$ and using $\mathbb E W^2=3K+1<C$ proves the weaker inequality. The second counterexample above shows why this observation alone cannot establish (9).

## 3. Minimal counterexamples to unimodality

For a fixed centered grid of spacing $2\delta$, include zero masses at every missing grid point. Require masses to be nonincreasing with distance from the origin. This is equivalent to a mixture of nested grid uniforms. One direction follows by adding their masses. For the other, write $p_m$ for the mass at $m\delta$, take the nonnegative weights $(m+1)(p_m-p_{m+2})$ and telescope over the allowed parity. This common grid supplies the same rounding function for all components.

**Failure of a common grid mixture occurs at two signs.** The weights $(3,1)$ give support $-4,-2,2,4$, with all four masses $1/4$. The successive gaps are $2,4,2$. No equally spaced grid can have this support as a contiguous centered interval. Equivalently, any grid containing these points has spacing at most two and must contain a missing point between $-2$ and $2$. One sign is itself uniform on a centered pair.

**Failure of unimodality even on the ordered support occurs at three signs.** The weights $(3,1,1)$ give support $-5,-3,-1,1,3,5$ and respective counts $1,2,1,1,2,1$ out of eight. The mass at $3$ exceeds that at $1$. With two nonzero signs the four masses are equal for unequal absolute weights, and equal absolute weights give counts $1,2,1$. Zero weights do not affect the distribution. Thus three is minimal under this weaker definition.

Dividing either example by its Euclidean norm preserves the obstruction. To realize the examples as residuals after removing two largest coefficients, prepend two weights of size three and then normalize. Allowing a different grid for every component would admit every symmetric law by mixing the centered pairs $\{-x,x\}$, but would remove the common rounding function needed above.

## Verification record

Run **python3 verify_rademacher.py**. The expected output is

~~~text
check_tables 21 passed
check_three_weights 14100680 passed
check_lattice_envelopes 39800 passed
check_ones_and_twos 2676500 passed
check_weak_inequality 16400 passed
~~~

The finite parts are exhaustive computer-assisted checks. No numerical approximation, simulation, or normal approximation is used.

