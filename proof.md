# A late return of two flavor spins

## Do the quantum echoes develop an Airy profile?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
New problem and supporting results for review.

Consider two oppositely polarized neutrino beams in the collective spin approximation. The factorized equations leave this exact initial alignment at rest. Quantum evolution instead amplifies fluctuations, makes a macroscopic excursion and can return with significant overlap with the original state.

We ask for the return probability near a particular late time, of order the **square** of the logarithm of the population per beam. The question concerns a coherent isolated model with no angular sampling or environmental decoherence.

**Results here.** We derive a pulse formula at the first macroscopic excursion and a quantum return operator up to overall phase. The latter determines the survival probability after any fixed number of returns. In this limiting model an Airy profile follows when the number of returns is then taken large.

Our open question asks whether that profile survives the simultaneous limit. A residual-based checker is included for finite populations. The checked values still fluctuate substantially on the proposed late scale. They should not be extrapolated as a proof for or against convergence.

\newpage

# Two equal beams

Use $\hbar=1$, with $n$ spin halves per beam, and collective spins $J_A,J_B$ of length label $n/2$. The dimensionless two-flavor forward-scattering Hamiltonian for this question is
$$
      J_B^z-J_A^z+\frac{2}{n}J_A\cdot J_B .
$$
Start at $m_A=-n/2$, $m_B=n/2$. Take the flavor axis aligned with the one-body axis; the only seed is quantum fluctuation. This is the homogeneous two-beam bipolar model, not a spatially resolved system of wave packets.

For comparison with Lacroix et al., equations (2) and (6), take $N=2n$, their vector along negative $z$ and $\Omega=1$. We use twice their dimensionless Hamiltonian. The model is idealized: all particles of a beam are coupled symmetrically and its total spin is conserved.

The initial state stays in the sector $m_A+m_B=0$. In the basis $|k\rangle$ with $m_A=-n/2+k$, $m_B=n/2-k$, subtract the scalar initial diagonal value $n/2$. The resulting real symmetric matrix $H_n$, indexed by $0\le k\le n$, has
$$
   (H_n)_{kk}=-2k^2/n,\qquad
   (H_n)_{k,k+1}=a_k=(k+1)(1-k/n)
$$
and only the indicated diagonal and nearest-neighbor couplings. The two spin ladder factors each give the square root of $(n-k)(k+1)$, and the linear terms cancel on the diagonal.

\newpage

# Precise question

Set $U_n(t)=\exp(-itH_n)$ and
$$
           p_n(t)=|\langle0|U_n(t)|0\rangle|^2 .
$$
All logarithms are natural. Use $n\ge3$ and
$$
\begin{aligned}
 L_n&=\log(8n), &m&=\lfloor\log n\rfloor,\\
 b&=\gamma_{\rm E}+\log 2, & d&=(7\zeta(3)/4)^{1/3},\\
 t_n(s)&=m(L_n+b)+d\,m^{1/3}s .
\end{aligned}
$$
Here $\gamma_{\rm E}$ is Euler's constant and $\zeta$ is the Riemann zeta function.

**Prove or disprove:** locally uniformly for real $s$,
$$
       m^{2/3}p_n(t_n(s))
           \ \longrightarrow\ \frac{\pi^2}{d^2}\operatorname{Ai}(s)^2 .
$$
Use the standard decaying Airy function, normalized by the oscillatory integral of $\exp(i(v^3/3+sv))$ over the line divided by $2\pi$.

The question is about a specified time window. There is no fit of an $n$-dependent center, time averaging, smoothing in particle number, or maximization over nearby peaks. A disproof can use a subsequence and a sequence of $s$ in one fixed compact interval with discrepancies bounded away from zero.

\newpage

# A limit in the other order

We give the following results for review. Write
$$
 \rho(E)=\frac1{2\cosh(\pi E/2)},\qquad
 G(E)=2^{-iE}\frac{\Gamma((1-iE)/2)}{\Gamma((1+iE)/2)}.
$$
For **fixed** positive integer $j$,
$$
    \lim_{n\to\infty} p_n(jL_n+t)
       = \left|\int_{\mathbb R}e^{-itE} G(E)^j \rho(E)\,dE\right|^2
       =:p^{(j)}(t)
$$
locally uniformly in real $t$. In particular
$$
       \lim_{j\to\infty} j^{2/3}p^{(j)}(jb+d j^{1/3}s)
                     =\frac{\pi^2}{d^2}\operatorname{Ai}(s)^2
$$
locally uniformly in $s$. This second result alone says nothing about the rate of the first limit.

At the midpoint $L_n/2+t$ of the first excursion, the limiting distribution of the exchanged fraction $k/n$ in the specified initial state is that of
$$
                      \frac{2e^{2t}u}{(1+e^{2t}u)^2},
                \qquad u\sim\operatorname{Exp}(1).
$$
This is an occupation measurement, distinct from the return probability. Its proof will also give operator information essential for recovering the return phase.

\newpage

# Outline of the return argument

Use the common Hilbert space $\ell^2(\mathbb N_0)$ and extend $H_n$ by zero outside its block. The unitary is the identity there. At fixed times the matrix converges dynamically to a half-line generator $H_\infty$. At the growing time
$$
             T_n=L_n/2
$$
we will instead study the **observables** of exchanged fraction and its velocity. Their limits can be proved from a closed acceleration identity, with no quantization assumption.

On the limiting excursion the fraction and velocity together identify position on a single orbit. Comparing these observables at $T_n$ and $-T_n$ then determines any weak limit of $U_n(2T_n)$ up to a scalar. One must prove the scalar has modulus one; a weak limit of unitaries could even vanish.

We handle that issue on a compact interval **inside** the oscillatory part of the finite recurrence. Two local wave amplitudes exist there by an elementary transfer estimate. On each of the two velocity branches the matrix of limiting densities of two evolved states has rank at most one. This forces full modulus. No assumption about the absence of a contribution near a turning point is needed in this comparison.

Finally the fixed-time group determines the phase in spectral coordinates. Its first nontrivial variation after a linear delay is cubic, giving the comparison on page 4.

\newpage

# Exact identities

In the physical block let $K|k\rangle=k|k\rangle$ and write $A|k\rangle=a_k|k+1\rangle$, with zero at the right end. Put
$$
        X=K/n,\quad V=i[H_n,X],\qquad
        H_n=A+A^*-2K^2/n .
$$
Use zero extensions for the observables. A dot denotes Heisenberg differentiation $i[H_n,\cdot]$. Thus $\dot K=i(A^*-A)$ and the acceleration is
$$
 \ddot K=2[A^*,A]-\frac2n\{K,A+A^*\}
$$
with $\{B,C\}=BC+CB$. Here $[A^*,A]$ is diagonal with entries
$$
       a_k^2-a_{k-1}^2=(1-2k/n)(2k+1-2k^2/n)
$$
using $a_{-1}=a_n=0$. After cancellation of the cubic terms,
$$
        \dot X=V,\quad
        \dot V=4X-12X^2+(2-4X)/n-\tfrac2n\{X,H_n\}.
$$
The constant term uses the identity of the physical block.

A second exact identity is
$$
             V^2=\frac{2}{n^2}(AA^*+A^*A)
                                  -(H_n/n+2X^2)^2 .
$$
We use both identities also after conjugation by $U_n(t)$, writing $X(t)=U_n(t)^* X U_n(t)$ and similarly for the other operators.

\newpage

# The half-line representation

Let $H_\infty$ have zero diagonal and upper and lower couplings $k+1$. On finite vectors it is essentially self-adjoint by the Jacobi Carleman criterion since $\sum 1/(k+1)=\infty$. The bounded finite-block generators converge on that core, hence converge in strong resolvent sense. Their unitary groups converge strongly at fixed times, uniformly on compact time intervals.

For $\epsilon=+1,-1$ set on finite vectors
$$
      Q_\epsilon=2K+1+\epsilon i[H_\infty,K],
$$
now using $K$ on the whole half-line. Map into $L^2((0,\infty),du)$ by
$$
             |k\rangle\mapsto(-\epsilon i)^k e^{-u/2} L_k(u)
$$
with ordinary Laguerre polynomials. These functions are an orthonormal basis. The Laguerre recurrence gives multiplication by $u$ for $Q_\epsilon$ since
$$
     uL_k=(2k+1)L_k-(k+1)L_{k+1}-kL_{k-1}.
$$
The operator $H_\infty$ becomes $-\epsilon i(2u\partial_u+1)$ by $uL_k'=k(L_k-L_{k-1})$ and the same recurrence.

Follow this transform by $f\mapsto\sqrt2 e^y f(e^{2y})$ and call the resulting unitary $W_\epsilon$ into $L^2(\mathbb R,dy)$. Then $Q_\epsilon$ acts as $e^{2y}$ on the core, and $H_\infty$ is $-\epsilon i\partial_y$ by essential self-adjointness. Both signs take $|0\rangle$ to
$$
                      g(y)=\sqrt2 e^y e^{-e^{2y}/2}.
$$

\newpage

# Growth up to the moving window

For any fixed finite vector $f$, the occupation moments satisfy, for every positive integer $l$,
$$
         \langle U_n(t)f,(K+1)^l U_n(t)f\rangle
                             \le C_{l,f}e^{2l|t|}.
$$
Here and below take $n$ above the support of the fixed input. In fact the absolute time derivative is bounded by
$$
  \sum_{k=0}^{n-1} a_k((k+2)^l-(k+1)^l)
                           (|f_k(t)|^2+|f_{k+1}(t)|^2)
$$
where $f_k(t)$ are the evolving coefficients. Use $a_k\le k+1$. Collecting at index $k$ gives a weight bounded by $2l(k+1)^l+C_l(k+1)^{l-1}$ by binomial expansion. Induction with the integrating factor $e^{-2l|t|}$ proves the estimate, since the lower-order term then decays at least as $e^{-2|t|}$.

Thus $\|X(t)^l f\|\le C_{l,f} e^{2l|t|}/n^l$. Also $X,V$ are uniformly bounded and $[X,V]=O(1/n)$ in norm by tridiagonality. As $\|H_n f\|$ stays bounded, so does $\|H_n X(t) f\|$ by the first commutator equation. The acceleration in page 6 is bounded in norm even globally since $\|H_n\|=O(n)$.

\newpage

# The incoming random variable

Put $X_{n,\epsilon}(s)=X(\epsilon(T_n+s))$ and $V_{n,\epsilon}(s)=\epsilon V(\epsilon(T_n+s))$. For fixed $s\le0$ we claim
$$
 \limsup_n\|(e^{-2s}X_{n,\epsilon}(s)-2Q_\epsilon)f\|
                                         \le C_f e^{2s}
$$
on every finite vector. To prove this solve the linear part of the acceleration identity on the positive time parameter $t$ in direction $\epsilon$. Its solution including the constant forcing is
$$
 \frac1n\left[(K+\tfrac12)\cosh(2t)
                +\frac{\epsilon i[H_n,K]}2\sinh(2t)-\tfrac12\right].
$$
At $t=T_n+s$ this tends on finite vectors to $2e^{2s}Q_\epsilon$ since $e^{2T_n}=8n$.

On $f$ the omitted force at time $v\ge0$ has norm bounded by $C_f(e^{4v}/n^2+1/n)$ by page 8. Integrating with kernel $\tfrac12\sinh(2(t-v))$ gives error at most
$$
                        C_f(e^{4t}/n^2+e^{2t}/n).
$$
The second term here would **not** vanish at the desired scale. For this reason the small linear and energy terms require the refinement on the next page.

\newpage

# Refinement and moments

For the anticommutator use
$$
 \|\{X(\epsilon v),H_n\}f\|
       \le 2\|X(\epsilon v)H_n f\|+\|V(\epsilon v)f\|
       \le C_f e^{2v}/n.
$$
Indeed $H_n f$ ranges over a bounded set of fixed finite support. For the velocity use $\|Vh\|\le 2\|(K+1)h\|/n$ and page 8. This also bounds the small linear term after its factor $1/n$. Thus the total omitted force is at most $C_f e^{4v}/n^2$ and the integrated error at most $C_f e^{4t}/n^2$. This proves the claim of page 9.

Write $Y=e^{-2s} X_{n,\epsilon}(s)$ and $Q=2Q_\epsilon$. For every $l\ge1$,
$$
       \limsup_n|\langle f,(Y^l-Q^l) f\rangle|
                                  \le C_{l,f} e^{2s}.
$$
Use the sum of $Y^{l-1-j}(Y-Q)Q^j$. Each $Q^j f$ is finite. Move the powers of $Y$ onto the test vector, where their norms are bounded independently of $s\le0$ in the limit by page 8.

This argument identifies an entire incoming law, not only its first moment. For a unit finite vector the proposed law is that of $2u$ in the Laguerre representation. It has a density given by an exponential times a polynomial after scaling and is determinate by its moments.

\newpage

# A classical law on the excursion

Fix a unit finite vector. Extract a subsequence along which expectations of every word in $X_{n,\epsilon}(s),V_{n,\epsilon}(s)$ converge uniformly on compact $s$ intervals, by boundedness and the derivative estimates. Write $x,v$ for the limiting variables. They commute by page 8.

For precision, the limits at each $s$ are moments of a probability measure $\nu_s$ on a fixed rectangle. Indeed they define a positive functional on commutative polynomials by taking limits of adjoint products. In the associated inner product, multiplication by each variable is bounded by its common operator norm bound, by taking limits of squared norms. Quotient by zero-norm polynomials and complete. The two bounded commuting self-adjoint multipliers have a joint spectral measure in the unit vector represented by one.

For any fixed polynomial $p$ the integrated differentiation rule passes to the limit, yielding
$$
 \frac{d}{ds}\int p\,d\nu_s
     =\int\left[v p_x+(4x-12x^2)p_v\right]d\nu_s .
$$
To justify dropping the energy terms in products, commute $H_n$ to the right. Its commutators with either moving generator are bounded by the velocity and acceleration estimates. Its norm on the input is bounded, and the explicit coefficient is $O(1/n)$. Continuity of the limiting moments gives the displayed derivative.

\newpage

# One orbit and a stationary point

The second identity on page 6 gives
$$
                      v^2=4x^2(1-2x),\qquad 0\le x\le1/2
$$
on the support of $\nu_s$. Indeed the first term there is $4X^2(1-X)^2+O(1/n)$ on the block and the last square reduces to $4X^4$ in all fixed polynomial tests by the same commutation argument. Test also against the resulting polynomial defect to get zero mean square defect. Positivity of $X$ excludes the negative branch of $x$.

The transport law uniquely propagates $\nu_s$ by
$$
                 x'=v,\qquad v'=4x-12x^2.
$$
For example, cut off this smooth vector field outside a larger rectangle. Use time-dependent tests transported backwards by its flow. The identity extends to those tests by polynomial approximation with first derivatives on compact space-time boxes (or tensor Bernstein approximation). Their integral is constant along the measure evolution.

The zero point is stationary. The rest of the curve is parameterized one-to-one by
$$
       (F(y),F'(y)),\qquad F(y)=\tfrac12\operatorname{sech}^2 y ,
                        \qquad -\infty<y<\infty .
$$
Direct differentiation gives $F''=4F-12F^2$. Transport simply takes $y$ to $y+s$ from time zero. The turning point at $y=0$ presents no ambiguity for this phase-space evolution.

\newpage

# Identifying the full limit

As $s\to-\infty$, $e^{-2s}F(y+s)\to2e^{2y}$ pointwise; the stationary point instead contributes zero. Thus the scaled laws have a weak limit. Page 10 gives all limiting moments, with higher powers bounded for uniform integrability. Determinacy forces the limit to be the law of $2u$ in the corresponding Laguerre representation. It has no atom at zero.

Therefore the stationary mass vanishes, and the measure of $y$ at time zero has density $|W_\epsilon f(y)|^2$. This characterization is independent of the extracted subsequence. By polarization it applies also to matrix elements between finite vectors.

More precisely, for each fixed $s$ we have strong convergence
$$
\begin{aligned}
 X_{n,\epsilon}(s)&\longrightarrow W_\epsilon^* F(y+s)W_\epsilon,\\
 V_{n,\epsilon}(s)&\longrightarrow W_\epsilon^* F'(y+s)W_\epsilon .
\end{aligned}
$$
Indeed weak convergence follows from the matrix elements by density and uniform bounds; convergence of squared norms follows from the second moments. The same argument covers any fixed polynomial, and continuous functions of the fraction alone follow by approximation.

For the vacuum input $|0\rangle$, the $u$ law is $e^{-u}\,du$. Substitution into $F(y+t)$ gives the claimed first pulse. None of this has yet provided norm convergence of state vectors after a round trip.

\newpage

# What can return to low occupations?

Let $R_n=U_n(L_n)$ and pass to any subsequential weak operator limit $D$ (unit ball, separable space). The following exact relations hold at $s=0$, suppressed in the subscripts:
$$
        X_{n,-}R_n=R_n X_{n,+},\qquad
        V_{n,-}R_n=-R_n V_{n,+}.
$$
By strong convergence of the self-adjoint factors on page 13, $B=W_- D W_+^*$ commutes with multiplication by $F$ and anticommutes with multiplication by $F'$. Write $\mathcal I h(y)=h(-y)$. Then $\mathcal I B$ commutes with both multipliers.

Together they generate all bounded measurable multipliers: for instance $-F'/2F=\tanh y$ separates the points on the line. By the multiplicity-one spectral representation, $\mathcal I B$ must be a multiplier itself.

Also $R_n$ commutes with $U_n(t)$ for every fixed $t$. By page 7 their limits commute, so $B$ intertwines translations in opposite directions. Therefore $\mathcal I B$ commutes with all translations, making the multiplier constant almost everywhere. This proves
$$
                   W_- D W_+^*=\alpha\mathcal I,\qquad |\alpha|\le1.
$$
To prove equality we compare the forward and backward midpoint states in a bulk interval of occupations. Strong convergence of their *observables* alone would not justify equality.

\newpage

# A local rank test

Use the two states
$$
     h_n=U_n(-T_n)|0\rangle,\qquad f_n=U_n(T_n)|0\rangle .
$$
On any compact interval $I$ of positive length strictly inside $(0,1/2)$, look at the paired amplitude densities at $x=k/n$. Both sequences have norm one and $\|H_n h_n\|=\|H_n f_n\|=1$ since $H_n|0\rangle=|1\rangle$.

We show that the limiting two-by-two measure of these states on **each** velocity branch in $I$ has rank at most one as a density. Use tests
$$
                   \phi(X)+\chi(X)V
$$
with continuous functions supported in the interior of $I$. The two distinct velocity values there are
$$
                         v_\pm(x)=\pm2x\sqrt{1-2x}.
$$
The two tests together can separate the branches by solving two linear equations for the desired values of $\phi+\chi v_\pm$. Ordering of the factors is immaterial in the limit by polynomial approximation and the commutator estimate.

We establish this rank property on a further subsequence. It is enough to work on one such interval; the next argument avoids both the low-occupation endpoint and the turning point.

\newpage

# Compact amplitudes in the bulk

Use $z$ for either state, $r=H_n z$ and $Z_k=\sqrt n(z_k,z_{k-1})^\mathsf T$. The recurrence is
$$
 Z_{k+1}=\begin{pmatrix}2x/(1-x)&-1\\1&0\end{pmatrix}Z_k
            +O(n^{-1}) Z_k+\begin{pmatrix}\sqrt n\, r_k/a_k\\0\end{pmatrix}.
$$
Here $x=k/n$, $a_k\asymp n$, and the matrix error is uniform on a slightly larger compact interval. For $p(x)=\arccos(x/(1-x))$ the leading matrix has eigenvalues $e^{\pm ip}$ with columns $(1,e^{\mp ip})^\mathsf T$. Let $S(x)$ consist of these columns. It is smooth and uniformly invertible there.

Choose the same phases for both states with $\Phi_{k+1}-\Phi_k=p(k/n)$ and form
$$
        C_k=\operatorname{diag}(e^{-i\Phi_k},e^{i\Phi_k})
                                                  S(x)^{-1}Z_k.
$$
Then
$$
   \sum\|C_k\|^2=O(n),\qquad
   \sum\|C_{k+1}-C_k\|^2=O(1/n)
$$
on this range. Indeed each difference is bounded by $C(\|Z_k\|/n+|r_k|/\sqrt n)$ from the recurrence and smoothness of the basis. Piecewise linear interpolation on spacing $1/n$ gives bounded $H^1(I)$ norm. In one dimension this supplies uniform subsequential convergence for all four components across the two states.

\newpage

# Separating the two velocities

Denote the continuous amplitude limits for $z$ by $c_z^\sigma(x)$, $\sigma=\pm1$. Uniformly on the support of the tests,
$$
 \sqrt n\, z_k=\sum_\sigma e^{i\sigma\Phi_k} c_z^\sigma(x)+o(1).
$$
For $\sqrt n(Vz)_k$ the same formula holds with an extra factor
$$
   i x(1-x)(e^{i\sigma p(x)}-e^{-i\sigma p(x)})
                         =-2\sigma x\sqrt{1-2x}
$$
in each term. This follows by using the neighboring terms in
$(Vz)_k=i(a_k z_{k+1}-a_{k-1}z_{k-1})/n$.

Cross terms between different phases tend to zero in normalized sums. Indeed $e^{2i\Phi_k}$ is a forward difference of the same sequence divided by $e^{2ip(k/n)}-1$, with denominator bounded away from zero. Summation by parts for smooth weights gives bounded unnormalized sums. Uniform approximation then suffices for continuous weights.

Consequently on the branch labeled by $\sigma$ the limit for a pair of states $z,w$ has density
$$
                        \overline{c_z^\sigma(x)}c_w^\sigma(x)
$$
against $dx$, with the test evaluated at the corresponding velocity. This gives the claimed rank condition, including the cross entry; a calculation retaining just the marginal in $x$ would have two phases at the same point.

\newpage

# No loss of modulus

Label the orbit at the midpoint by $y$ so that the physical pair is $(F(y),F'(y))$. By page 13 the diagonal measures in states $h_n,f_n$ are $|g(-y)|^2dy$ and $|g(y)|^2dy$, respectively. The sign change accounts for the backward velocity convention.

For a test $P(X,V)$ from page 15, $f_n=U_n(-T_n)R_n|0\rangle$, so the mixed entry equals
$$
        \langle0|P(X_{n,-},-V_{n,-})R_n|0\rangle .
$$
Move the test to the bra, where it converges strongly. In $W_-$ coordinates the ket converges weakly to $\alpha g(-y)$ using the coordinate of the backward transform. Reflecting that coordinate, the resulting mixed measure in the physical parameter is
$$
                   \alpha\,\overline{g(-y)}g(y)\,dy .
$$

On either velocity branch over the interior of $I$, $x=F(y)$ is a regular change of variable. The rank bound on page 17 therefore says
$$
                 (1-|\alpha|^2)|g(-y)g(y)|^2=0
$$
almost everywhere there. Both factors of $g$ are strictly positive at finite arguments, so $|\alpha|=1$. Thus every weak cluster point on page 14 is unitary. Weak convergence to it along the subsequence is strong by convergence of norms.

\newpage

# Spectral multiplier of the return

Let $S=W_-^*\mathcal I W_+$. We have proved that the strong cluster limits of the return, along subsequences of weak convergence, are scalar phases times $S$. In particular phases can be chosen to make $R_n$ converge strongly to $S$: align $\langle S0,R_n0\rangle$ to be real positive, where $0$ denotes the vacuum ket. Its modulus tends to one by the cluster description.

Use the Fourier transform $\widehat h(E)=(2\pi)^{-1/2}\int e^{-iEy}h(y)\,dy$. In $W_+$ coordinates $H_\infty$ is multiplication by $E$ after Fourier transformation. Since $W_+W_-^*$ reverses translations it is reflection in frequency times a unit-modulus multiplier. It fixes $g$, so it acts by
$$
       \widehat h(E)\longmapsto
           \frac{\widehat g(E)}{\widehat g(-E)}\,\widehat h(-E).
$$
This also follows from the simple spectral multiplicity of translations after composing with reflection.

By the Gamma integral,
$$
          \widehat g(E)=\frac{2^{-(1+iE)/2}}{\sqrt\pi}
                                      \Gamma((1-iE)/2) .
$$
It never vanishes. Thus $S$ acts in the forward spectral representation by $G(E)=\widehat g(E)/\widehat g(-E)$. By the Gamma reflection identity $|\widehat g(E)|^2=\rho(E)$ on page 4.

\newpage

# Fixed returns

For fixed integer $j$ the aligned powers converge strongly to $S^j$, by telescoping the product of uniformly bounded operators. Moreover $U_n(t)$ tends strongly to $e^{-itH_\infty}$ uniformly on compact time intervals. Consequently
$$
 |\langle0|U_n(t)R_n^j|0\rangle|^2
       \longrightarrow
       \left|\int e^{-itE}G(E)^j\rho(E)\,dE\right|^2 .
$$
The phase needed for the single return can depend on $n$ but disappears from the squared modulus.

As a check, at $j=1$, $t=0$ the amplitude in the limiting formula is also the overlap of $g$ with its reflection:
$$
        \int_{\mathbb R}2\exp[-\cosh(2y)]\,dy=2K_0(1),
$$
where $K_0$ is the modified Bessel function. Thus the probability tends to approximately $0.70904631$. For $j=2$, $t=0$ the Fourier integral gives approximately $0.20616163$.

The simplicity of the return phase is specific to the single incoming channel in this block. We have not used a random ensemble of initial perturbations or replaced the return by a classical recurrence. We next analyze the actual multiplier, still after taking the population limit first.

\newpage

# A cubic stationary phase

Write $G(E)=e^{i\varphi(E)}$ with continuous odd phase zero at the origin. The logarithmic derivative of Gamma gives
$$
    \varphi'(E)=-\log2-\Re\psi((1+iE)/2),
$$
where $\psi$ is the digamma function. Using its series with $u_k=k+1/2$,
$$
       b-\varphi'(E)=\sum_{k\ge0}
              \frac{(E/2)^2}{u_k(u_k^2+(E/2)^2)} .
$$
Here $\psi(1/2)=-\gamma_{\rm E}-2\log2$. The difference increases strictly with $|E|$ and is bounded below by a positive constant times $\min(E^2,1)$.

Taylor expansion gives
$$
       \varphi(E)=bE-\frac{7\zeta(3)}{12}E^3+O(E^5)
                 =bE-d^3E^3/3+O(E^5),
$$
since $\sum u_k^{-3}=7\zeta(3)$. For the delay $t=jb+d j^{1/3}s$, set $v=d j^{1/3}E$. Then $j\varphi(E)-tE$ tends to $-v^3/3-sv$ uniformly for bounded $v,s$.

The linear delay has a fixed sign in this formula. Reversing the Gamma ratio while keeping the same delay would move the predicted feature by a time of order $j$.

\newpage

# Airy limit and the missing estimate

Fix $|s|\le M$ and cut the integral at $|v|=D$, with $D$ large depending on $M$. For large $j$ the derivative in $E$ of the phase on either tail is monotone, negative and of magnitude at least $cD^2 j^{1/3}$, by page 21. The first derivative oscillatory bound (or integration by parts) with the bounded-variation weight $\rho$ bounds each tail by $C D^{-2}j^{-1/3}$.

Thus after multiplying by $j^{1/3}$, passing to the limit on bounded $v$, and sending $D$ to infinity, the limiting amplitude is
$$
                  \frac{2\pi\rho(0)}d\operatorname{Ai}(s)
                         =\frac{\pi}{d}\operatorname{Ai}(s).
$$
The negative phase gives the same real Airy integral. This proves the second formula of page 4 after squaring.

## Why the order matters

Strong operator convergence controls powers at fixed exponent. For $m=\lfloor\log n\rfloor$ the telescoping argument would apply the return error to states depending on $n$ and would add $m$ errors. The required amplitude itself shrinks like $m^{-1/3}$. In addition the delay within the window grows with $m$. A diagonal sequence realizing the iterated limit somewhere would not prove the statement at this prescribed $m$.

\newpage

# A sufficient spectral test

Here are quantitative conditions that would imply page 3. They are **not assumed in the question** and are not established here. Put
$$
             h_n(E)=L_n E+\varphi(E),\qquad A=2\log m .
$$
For large $n$ use a smooth cutoff $\chi_A$ equal to one on $[-A,A]$ and zero outside $[-A-1,A+1]$, with fixed smooth end transitions and $0\le\chi_A\le1$. Write $\nu_n$ for the spectral measure of $H_n$ in $|0\rangle$.

Choose any real offsets $\alpha_n$. On $[-A-2,A+2]$ the phase $h_n$ increases for large $n$. Form the grid $x_\ell$ there satisfying
$$
               h_n(x_\ell)=\alpha_n+2\pi\ell .
$$
Define the positive atomic weights
$$
              w_\ell=\frac{2\pi\,\rho(x_\ell)\chi_A(x_\ell)}
                                         {h_n'(x_\ell)} .
$$
It suffices to show that each grid point with nonzero weight can be moved to $y_\ell$ with
$$
 \max_\ell |y_\ell-x_\ell|=o(m^{-7/3}),\qquad
 \left\|\nu_n-\sum_\ell w_\ell\,\delta_{y_\ell}\right\|_{\rm TV}
                                                    =o(m^{-1/3}).
$$
Total variation means total absolute mass. The conditions control both energy locations and overlaps. They are only one possible route.

\newpage

# How the spectral test works

Moving back to $x_\ell$ changes the survival amplitude by $o(m^{-1/3})$ because $|t_n(s)|=O(m^2)$ on compact $s$ intervals and the total grid weight under the hypotheses tends to one. At $x_\ell$ we can replace $e^{-imL_n x_\ell}$ by
$$
                  e^{-im\alpha_n}e^{im\varphi(x_\ell)} .
$$
Discard the common phase. By ordinary Poisson summation in $h_n(E)-\alpha_n$, the weighted sum at the remaining delay $t=mb+d m^{1/3}s$ is the sum over integers $k$ of
$$
 e^{-ik\alpha_n}\int\rho(E)\chi_A(E)
         \exp\big(i[m\varphi(E)-tE+k h_n(E)]\big)\,dE.
$$
For this formula the integrand in the grid variable is smoothly extended by zero; the grid spacing is $2\pi$ and the Jacobian cancels the one in $w_\ell$. The zero index gives the desired limiting-model amplitude up to $O(e^{-\pi A/2})$, absorbed in the required error.

It is not enough to declare the grid dense. The integrands oscillate on a scale comparable to its spacing. Nonzero indices can have stationary points. We estimate their total contribution next; the offsets need no regularity.

\newpage

# Bounding the nonzero indices

On the support of the cutoff, $|\varphi'|\le C(1+A^2)$ by the series on page 21; $\varphi'',\varphi'''$ are bounded globally by the absolutely summable differentiated digamma series. This proves the monotonicity assertion of page 23 since $L_n/m\to1$.

For $|k|\ge C_0(1+A^2)$ with sufficiently large $C_0$ the derivative
$$
             k h_n'(E)+m\varphi'(E)-t
$$
has modulus at least $c m |k|$. Its next two derivatives are $O(m+|k|)$. Two integrations by parts bound the integral by $C/(m^2 k^2)$, as the amplitude and its first two derivatives have uniformly bounded $L^1$ norms.

For the remaining nonzero indices, the derivative has modulus at least $cm$ on a sufficiently small fixed interval about zero, since $h_n'/m\to1$ uniformly and $\varphi'(0)=b$. Integrate by parts once there. On each side outside this interval,
$$
              |(m+k)\varphi''(E)|\ge c m/(1+A)^3
$$
on the integration range. Indeed all derivatives of the summands in $b-\varphi'$ have the same sign **at first order** on a given side, and the $k=0$ summand of that series alone suffices. The second derivative oscillatory bound gives $C(1+A)^{3/2}/\sqrt m$ per integral. Even summed over $O(1+A^2)$ indices this is $o(m^{-1/3})$. This proves sufficiency, uniformly on compact $s$ intervals.

\newpage

# A check for finite returns

For finite $n$ use any real approximate modes $v_l$, with frequencies $E_l$ and $c_l=(v_l)_0$. No normalization, orthogonality, eigenvalue separation or completeness guarantee is required. Set
$$
   r_0=\left\||0\rangle-\sum_l c_l v_l\right\|,\qquad
   r_1=\sum_l|c_l|\|(H_n-E_l)v_l\|.
$$
By unitarity and the variation-of-constants formula,
$$
 \left|\langle0|U_n(t)|0\rangle-\sum_l c_l^2e^{-it E_l}\right|
                                  \le r_0+|t|r_1 .
$$
Indeed the superposition of the approximate solutions has initial discrepancy $r_0$ and Schrödinger residual bounded in norm by $r_1$ at every time.

The file **echo.py** obtains trial data from a real tridiagonal solver on the interval $(-26,26]$. Ball arithmetic then verifies these two norm bounds from the actual returned numbers and the exact matrix. The initial discrepancy covers missing spectral weight without relying on the selection routine. The code encloses the absolute amplitude, squares the enclosure, and scales when needed.

The test checks actual finite values, not the small-error conditions on page 23. In particular a discrepancy much larger than the verified numerical error can still be a finite-size effect.

\newpage

# Finite-size results

At the delays specified on page 3 the checker gives the following scaled probabilities $m^{2/3}p_n(t_n(s))$. The three finite rows are displayed to within $0.00001$. The last row is the proposed limiting profile from the iterated limits.

$$
\begin{array}{r|r|ccc}
 n & m &s=-1 & s=0 & s=1\\ \hline
 128&4&1.33183&0.74088&0.46675\\
 512&6&0.90674&1.45316&0.15803\\
 2048&7&1.06249&1.51946&0.06140\\ \hline
 \text{Airy}&&1.72428&0.75773&0.11004
\end{array}
$$

In contrast, at **fixed** return number with no extra delay we get unscaled probabilities:

$$
\begin{array}{r|cc}
 n &L_n& 2L_n\\ \hline
 128&0.73245&0.24768\\
 512&0.71748&0.22295\\
 2048&0.71154&0.21099\\ \hline
 \text{limit} &0.70905&0.20616
\end{array}
$$

The different behavior is the reason to specify the growing clock and the compact-uniform claim. The values do not show monotone approach, and the finite numbers in the upper table should not be read as evidence that the proposed limit must hold.

\newpage

# Context: collective oscillations

* D. Lacroix et al., [Role of non-gaussian quantum fluctuations in neutrino entanglement](https://arxiv.org/abs/2205.09384v2), Section II, equations (2) and (6). We use their two collective spins, with the normalization specified on page 2. A permutation-symmetric beam of $n$ spin halves carries one spin-$n/2$ representation.
* J. D. Martin et al., [Classical and Quantum Evolution in a Simple Coherent Neutrino Problem](https://arxiv.org/abs/2112.12686v2), particularly their two-beam reduction and bipolar comparisons. Large populations at given time or given initial tilt do not implement the increasing return index on page 3.
* R. Bhaskar, A. Roggero and M. J. Savage, [Time Scales in Many-Body Fast Neutrino Flavor Conversion](https://arxiv.org/abs/2312.16212v2). Their ensemble of crossing times of different echoes concerns another observable and model.

Here the interaction has inverse-population normalization throughout. The limit grows the two spin labels, not a spatial box at fixed density with local couplings. No extrapolation to a particular supernova geometry is proposed. The observable tests quantum coherence in a reduced many-body problem in which the unseeded factorized spin equations give no excursion at all (all effective fields are collinear with the spins).

\newpage

# Context: the unstable orbit

* O. Babelon, L. Cantini and B. Douçot, [A semiclassical study of the Jaynes–Cummings model](https://arxiv.org/abs/0903.3113v2), especially Sections 6–7. They discuss a succession of pulses and the importance of nonuniform spacings at longer times in a spin-oscillator problem. Our finite two-spin matrix, observable and simultaneous limit differ.
* Y. Le Floch and Á. Pelayo, [Symplectic geometry and spectral properties of classical and quantum coupled angular momenta](https://arxiv.org/abs/1607.05419v2), especially Section 4 and Conjecture 4.8. This is useful context for singular quantization. We do not assume the conjectured rules or infer uniform spectral-measure estimates from eigenvalue asymptotics.
* S. Vũ Ngọc, [Bohr–Sommerfeld conditions for integrable systems with critical manifolds of focus-focus type](https://arxiv.org/abs/math/9810137v1). Singular spectral rules motivate looking for a phase correction; we instead derived our fixed-return phase in the time domain.

We did not locate an earlier statement or resolution of the precise Airy limit on page 3. The sufficient test is not an assertion that an existing spectral theorem already supplies its hypotheses. The supporting limits, numerical enclosures and question here are for review.
