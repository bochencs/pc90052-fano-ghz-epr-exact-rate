# One spectral price for all Fano lines

Throughout, **[M]** is OpenAI, *The matrix multiplication exponent is nine fourths*, November 24, 2026 edition. We use arguments inside that paper, not a converse to its rank theorem. The accompanying [dependency audit](dependency_audit.md) specifies the changes to those arguments. Logarithms are natural unless marked otherwise.

On the sites $V=\mathbb Z/7$, let $\Delta_A(q)$ share a single $q$-valued index among the sites in $A$, with unit legs elsewhere. Thus it is the sum over $j=1,\ldots,q$ of the products of $e_j$ on $A$. Write $\Delta_7(q)=\Delta_V(q)$ and set
$$
\mathcal L=\{i+\{0,1,3\}:i\in V\},\qquad
S=\bigotimes_{A\in\mathcal L}\Delta_A(2),\qquad
T=\bigotimes_{e\in\binom V2}\Delta_e(2).
$$
Products group legs site by site. Write $X\ge Y$ if one linear map per site sends $X$ to $Y$. Use the rate convention $R^*=\sup\{m/n:S^{\otimes 2n}\ge T^{\otimes m},\ m,n\ge1\}$ over $\mathbb C$.

**Theorem.** Every such finite restriction satisfies $9m\le8n$, and $R^*=8/9$. In fact one seven-site spectral point gives binary logarithms $2/D_7$ on every pair label and $8/(3D_7)$ on every triple label, for one $8/3\le D_7\le7$.

## 1. Why a moving family exists

Fix any prime $p$, $k=\mathbb F_p$, $F=\bar k$. We use the spectral geometry recalled in [M, §3]: on a finite placement of positive diameter a price is $H=D\log\phi$ for a spectral point at scale $D>0$. A common label costs its rate times $\log q$; two-site rates are distances. Trivial legs do not change prices. We use the complete CAT(0) extension, joint geodesic convexity, transport (3.1), and pointed spectral ultralimits of §3.2.

Let $K_0=\operatorname{Frac}(F(\mathcal U)[t^{\mathbb Q}])$ for uncountably many indeterminates, with lowest-exponent valuation $\nu$. Let $\mathcal O$ and $J$ be the sets of nonnegative and positive valuation, respectively. Motion means the existence of the sites $x_z$, $z\in J$, of [M, §7, conditions 1–3]: common translations and variable permutations preserve all prices; affine tests $x_{a_i+b_i c}$ satisfy specialization and the inverse-length star inequality (7.1) with the indicated freshness and domain conditions; the family is nonconstant and continuous at zero in the valuation topology.

**Claim.** Motion holds over $F$.

Suppose otherwise. We first recover the conclusion of [M, Theorem 12.1] **without** its exponent hypothesis. In its proof, take a nonzero univariate polynomial family $U$, opening list $L$, and positive integer multiplier $M$. At the Gauss lift $P$ with fresh residue variable $s$, (12.1) gives assisted cost $B$ for every $U(s+z)$, $z\in J$. Pin $U(s+z)^{\otimes M}$ as in Lemma 5.3, obtaining objectives $V_z$ of common minimum $b$. For a list of $m$ parameters and a nonzero ordinary test $W$, (12.2) gives the pinned price as
$$
\lim_{j\to∞}\left[\beta_P\left((\bigotimes_i V_{z_i})^{\otimes j}\otimes W\right)-jmb\right].
$$
The lists of openings are separate; uniqueness identifies repeated sites. Fix one opening. Permutations preserve these expressions after relabelling; translating all parameters by $w\in J$ replaces $s$ by $s+w$, preserving generic price by Lemma 6.2. For affine tests the tensor inside is polynomial in $c$. Apply that lemma **before** subtracting the common constant and passing to the limit. This gives both comparisons, including the outer end when admissible. On p. 45 the common nonzero reduction and (5.2), (5.6) give
$$
2c_D\sum_{i\in L}d(x_{z,i},x_{0,i})^2
\le M D\log(1+\exp((C-\nu(z))/D)),\qquad c_D>0.
$$
At fixed $M$ this tends to zero. Thus any nonconstant opening would itself exhibit motion. All are constant. This replaces the appeal to Theorem 7.1 and Lemma 2.4 on p. 45.

In particular the common minimizing placements identify the openings also for valued coefficients by transport. The bounded pin penalties give cost at most $a(B+C_0/M)$ for $a$ translated copies, hence $aB$ as $M$ grows. As on p. 46, for any fixed power and constant closure specialize the shifts to $t^r u_i$ with independent $u_i$. The Gauss coefficient estimate loses at most $r\deg P_0$ for the resulting polynomial $P_0(v)$ evaluated at $v=1$ instead of $t^r$; let $r\downarrow0$. The substitutions $u_i\mapsto s+u_i$ are invertible over $F(s)$. Cyclic regrouping of copies of $\bigotimes_i U_i$ and superadditivity of assisted cost give the different-family case; interpolation through finitely many tuples gives several variables. This proves synchronization. Theorem 5.1 and clearing denominators on dense opens as in Corollary 12.2 now give simultaneous pricing, including rational families.

There are **two** uses downstream. First Lemma 14.2 uses simultaneous pricing at the added sphere position. Its proof and Theorem 14.1 give (14.4)–(14.5); at projected positions the latter give (15.3), hence Theorem 15.1 and Corollary 15.2. In Lemma 17.1 use these directly over $F$ instead of inferring the exponent hypothesis there. Scalar extension preserves joint evaluations (§3.2). This works for every finite extension of $k$, with the same algebraic closure. The permutation and routing arguments of §§17–18 now give both sorting bounds of Theorem 16.1. Second, Corollaries 14.3–14.4 give the comparison tensor for (20.4). At scale one the weighted transport minimum $M_u$ is at least $\min_i u_i>0$ by transport of the full diagonal. The two prices are bounded above for the demand by $b(\log 2)M_u$ and equal for the supply to $b(c_0\sqrt C M_u+o(1))$, uniformly at fixed grid, with $c_0\sqrt C>2\log 2$. Thus §3.2 gives (20.4) without any exponent assumption. Sections 19–22 give Lemma 19.1.

With these inputs §§23–27 prove (2.1): the strict saving in (27.1) comes from the ordinary sorting exponent $1<p_{\rm sort}<2$, not from a multiplication algorithm. The replication is uniformly $n^{o(1)}$ at fixed $k,\eta$. See the audit for the intermediate dependencies.

Now use the distinctness tensors of Theorem 2.2. Fix $n=2w\,2^w$, $h=\lceil\log_2 n\rceil$, $0<\eta<\sigma$ and an integer $J_0>2/\gamma$ with $\gamma$ from (2.1). Sorting and adjacent comparisons give initial size $O(nw^2)$ as in Proposition 2.3. At fixed $n,h$, (2.1) changes size per exterior bit by $x'\le h^{-\gamma}x+h^\eta$. Inductively through $J_0$ steps multiplicity is $n^{o(1)}$, size $n^{1+o(1)}\le n^{1.05}$ and exterior count at least $n$. Finally multiplicity $q\le2^w$ and $x=O(w^\eta)$. Trivalency gives volume $O(qnw^\eta)$, contradicting (2.2). This proves the claim.

## 2. A single tangent for all centers

Apply [M, §§7.1–7.3] **once**. The displacement threshold (7.2)–(7.3), rescaling by $2/(k_0\varepsilon)$ for left slope $-k_0$, and the midpoint argument (7.4)–(7.5) give disk points at rational depths $v\le1$ with
$$
d(P(z,v),P(z',w))=v+w-2\min\{v,w,\nu(z-z')\}. \tag{7.6}
$$
Here $\nu(0)=+∞$. Distinct constants have unit differences. Their paths at depths $[0,1]$ are unit-speed segments issuing from $O=P(0,0)$, with cross distances $v+w$; complete by continuity. By the last paragraph of §7.3, harmonic depths are allowed in (7.1) by Lemma 5.2 using a common distant leaf. Constant depths allow specialization. Along $c=\xi+t^r u$ with affine depths, prices are convex in rational $r$, hence continuous in the interior. At zero the generic values for $\xi+u$ and $u$ agree for integral $\xi$ by two specializations.

Choose any finite set of distinct constants. At fixed nonnegative radial coordinates $a_i$ take depths $\tau a_i$ and divide prices and distances by $\tau\downarrow0$. For nonzero $X$ the price before division is convex in $\tau$, vanishes at zero and lies between zero and $\tau\sum_i a_i\log\dim X_i$ by (3.1), where $X_i$ denotes its leg space. Thus the quotient has a limit. One pointed spectral ultralimit realizes all these limits simultaneously, with infinite rays; replacing $\tau$ by $c\tau$ gives radial homogeneity for $c>0$. We now compute the prices on any three of these very rays.

**1. Centers.** Fix distinct $A,B,C\in F$ and take a fresh indeterminate $u\in\mathcal U$ as the fourth center, whose residue is distinct from every element of $F$. Use also a spare $a\in F\setminus\{A,B,C\}$. For $c=Z+t^r u$ with $Z$ one of the three, $r>0$, the difference from $Z$ has valuation $r$, the others zero. At $r=0$ all three valuations are zero. For the spare arm all differences have valuation zero, and for $t^{-r}u$ all have valuation $-r$. These facts use nonzero differences, not nonzero centers: if $Z=0$ the first difference is simply $t^r u$; if none is zero even $a=0$ is allowed. No affine invariance of the chosen rays is assumed.

**2. The star.** Let $Q(\ell)$ be the generic four-site label rate at equal depth $0<\ell<1$. For the following star comparison restrict to $0<\ell\le1/2$; $d_0=\lim_{\ell\downarrow0}Q(\ell)/(2\ell)$ exists by convexity and $Q(\ell)\le4\ell$. Initially take rational lengths. On each collision arm of length $2\ell$ raise the colliding depths at slope $1/2$, lowering the others at slope $-1/2$. Equation (7.6) gives within distances $2\ell-r$ and cross distances $2\ell$. At the end the grouped label is a wire of rate $2\ell$ (the vectors $e_j\otimes e_j$ are independent). Add the spare and outer arms of length $\ell$, with twice-slopes $(1,1,1,1)$ and $(0,0,0,-4)$. Along with the three collision rows the column sums vanish. The spare end costs at most $Q(3\ell/2)$ by specialization. The outer end has fourth point $P(t^{-\ell}u,-\ell)=P(0,-\ell)$; denote its rate by $Q^-(\ell)$.

Start the outer motion instead at fixed small depth $\lambda$ and stop at $0<R<\lambda$. Its fourth point $Y=P(t^{-R}u,\lambda-2R)$ has distance $\lambda$ from $O$, since the minimum in (7.6) is $-R$. For $0<\ell\le R$, $d(P(0,-\ell),Y)=\lambda-\ell$, so the contraction about $O$ by $\ell/\lambda$ gives precisely the outer endpoint configuration. Joint convexity bounds $Q^-(\ell)/(2\ell)$ by $Q(\lambda,R)/(2\lambda)$ for this stopped rate. First take the upper limit in $\ell$, then $R\downarrow0$ (the signed ray extends convexly across zero at fixed $\lambda$), then $\lambda\downarrow0$. The upper limit is at most $d_0$. Thus [M, (7.7)] reads
$$
0\le3\frac{2\ell-Q(\ell)}{2\ell}+\frac{Q^-(\ell)-Q(\ell)}{\ell}
+\frac{Q(3\ell/2)-Q(\ell)}{\ell}.
$$
The upper limit of the right side is at most $3(1-d_0)+0+d_0$, so $d_0\le3/2$.

**3. Approach to a collision.** Put $L=2\ell$, $h=L-r$, with $0<h<L$, on the arm toward $C$, writing $D'$ for the moving site. The depths of $A,B,C$ are $h/2,h/2,L-h/2$ on their fixed rays. The pairs $AB,CD'$ have distance $h$, all cross pairs distance $L$. The four-site rate satisfies by the chord bound
$$
L\le Q_\ell(h)\le L+(h/L)(Q(\ell)-L)\le L+(1/2+o(1))h.
$$
The lower bound discards two legs to leave a cross wire.

**4. Decoder.** For fixed $\epsilon>0$ use [M, Lemma 8.2] with saving $\delta>0$ along unbounded fourth powers $N$. Put $s=N^{1/2}$, $q=N^{1/4}$. Duplicate the output of the $s\times q$ by $q\times s$ product:
$$
U_N=\sum_{i,i'\le s,\ j\le q} e_{ii'}\otimes e_{ii'}\otimes e_{ij}\otimes e_{ji'}.
$$
The independent indices give two triple labels and a wire, so its price in units of $\log N$ is $(D_{ABC}+D_{ABD'})/2+h/4$. Both triples have distance arms $(h/2,h/2,L-h/2)$. Proposition 8.1 gives each at least $L+h/4$: the sum of arms is $L+h/2$ and the reciprocal correction is at most $h/4$.

For output $e=(i,i')$, write its bilinear form as $S_e+R_e$ as in the lemma. Sharing $e$ at all four sites and a wire of size $\lfloor N^\epsilon\rfloor$ on $CD'$ implements the short rows (pad decompositions by zeros), costing at most $Q_\ell(h)+\epsilon h$. The residual flattening across $AB\mid CD'$ has rank at most $\dim\langle R_e\rangle\le N^{1-\delta}$. Send that rank on $AC$, prepare the two grouped factors locally, then deliver the $B,D'$ legs on $AB,CD'$ of dimensions $N,N^{3/4}$ respectively. Cost is at most $(1-\delta)L+2h<L$ when $h/L<\delta/2$. A zero residual can simply be omitted. Ordinary addition is a restriction of direct sum, costing at most the maximum plus $D_{ABCD'}\log 2$ **before** division. At fixed placement let $N$ tend to infinity first. Subtracting the lower bound on $D_{ABD'}$ gives
$$
D_{ABC}\le L+(1/4+2\epsilon+o_{\ell\downarrow0}(1))h.
$$

**5. Contact.** At fixed rational $b=2L/h-1$ large enough that $2/(b+1)<\delta/2$, divide by $\tau=h/2$ and let $\ell\downarrow0$. In the original common tangent the triple rate satisfies
$$
b+3/2+1/(4b+2)=D_*(1,1,b)\le D(1,1,b)\le b+3/2+4\epsilon,
$$
where $D_*(a)=\sum a_i-(\sum 1/a_i)^{-1}$ with zero correction at a zero arm. By transport this extends to all sufficiently large real $b$. Taking the upper limit of the defect as $b$ grows and then $\epsilon\downarrow0$ gives contact at infinity. Proposition 8.1 on these homogeneous infinite rays gives equality for every positive triple, in particular $8/3$ at unit lengths. Only the auxiliary comparison varied with the triple. Hence all 35 triples on seven chosen rays are sharp simultaneously.

## 3. Normalization and change of characteristic

Write $H_\tau$ for the price on the seven sites at common depth $\tau$, $H$ for the tangent price at unit lengths. By [M, §3.1], $H_\tau=D_\tau\log\phi_\tau$ on nonzero tensors with $D_\tau=H_\tau(\Delta_7(2))/\log 2$. The positive diameter ensures $D_\tau>0$. We have
$$
D_\tau/\tau\longrightarrow D_7=H(\Delta_7(2))/\log 2\in[8/3,7].
$$
Indeed discarding legs gives any triple, and transport from the origin costs at most seven unit wires. Thus $\phi(0)=0$ and $\phi(X)=\exp(H(X)/D_7)$ otherwise are the pointwise limits of $\phi_\tau$. In particular the limit preserves zero, unit, direct sums (addition), grouped products (multiplication) and every restriction inequality. The full diagonal is a sum of $q$ units, hence has value $q$. The pair and triple binary logarithms are $2/D_7$ and $8/(3D_7)$, not the unnormalized rates. This proves the assertion over every $\overline{\mathbb F}_p$.

**Reduction lemma.** Every finitely generated subring of $\mathbb C$ containing $1$ admits a unital map into some $\overline{\mathbb F}_p$, with $p>M$ if $1/M!$ is adjoined first. Take a maximal ideal of that enlarged ring. Its residue field cannot have characteristic zero: it would be finitely generated as a $\mathbb Q$-algebra, hence a number field by Zariski's lemma. Clearing finitely many denominators makes all generators integral over $\mathbb Z[1/d]$ for one integer $d>0$. Then even $1/q$ for a prime $q\nmid d$ would be integral over this ring, impossible by multiplying the monic equation by the appropriate power of $q$ and reducing modulo $q$. In positive characteristic Zariski's lemma gives a finite field, and inverting $M!$ excludes small primes.

**A single complex point.** Direct the pairs $(B,M)$ of finite subsets of $\mathbb C$ and positive integers by inclusion and increase. For each take a reduction of $\mathbb Z[B,\{x^{-1}:0\ne x\in B\},1/M!]$ and the corresponding point just proved. Evaluate any tensor in fixed coordinates by reduction when all entries belong to $B$, using zero as a placeholder otherwise. Nonzero entries stay nonzero on that tail. Values are bounded by the product of the leg dimensions by basis expansion. Take the joint ultralimit of all these values and $D_7$ along one ultrafilter containing every tail. For any given sum, product or restriction, include all entries of the operands, result and local maps in $B$. The coordinate identities then hold exactly under the same homomorphism. Passing to the limit preserves both semiring laws and order, including changes of basis in both directions. Zero, unit and full diagonals have the prescribed values. Continuity on $[8/3,7]$ preserves both logarithm formulas with the same limiting denominator. This constructs a seven-site spectral point over $\mathbb C$, not a global field reduction.

## 4. Exact conversion

The six ordered differences in $\{0,1,3\}$ are the six nonzero residues modulo seven. Thus every pair occurs on exactly one line. For a single complex restriction, the transfer to positive characteristic requires no ultrafilter: reduce the ring generated by the seven local matrices' entries with $1/2$ adjoined by the reduction lemma. The source and target powers are zero-one tensors, and the restriction equations are integral polynomial identities, so the same restriction holds over the resulting algebraic closure. Apply its point from §3 and cancel $D_7>0$:
$$
2n\cdot7\cdot(8/3)\ge m\cdot21\cdot2\quad\Longleftrightarrow\quad 9m\le8n.
$$
Conversely let $r_m$ be exact complex rank of the triangle of side $2^m$. It is the $m$th power of the side-two matrix multiplication tensor up to local permutations. By [M, Corollary 1.2] at side two, $\log_2 r_m=(9/4+o(1))m$. Set $n=\lceil(\log_2 r_m)/2\rceil$. On each line project the $2^{2n}$ labels to $r_m$ and apply the three maps of a rank decomposition. Tensor the incident maps at each site. Pair partition gives precisely $T^{\otimes m}$ and $m/n\to8/9$. This proves sharpness as a supremum, not finite attainment.

## 5. Checks on weaker bounds

**Singletons and support.** Each local basis records the incident bits, three for $S$ and six for $T$. In the normalized state every local string is equally frequent and the remaining sites determine it, so each singleton marginal is maximally mixed, also on powers. For nonnegative weights summing to one the lower singleton entropy optimization already reaches the log-dimension ceiling at the tensor itself. The upper singleton functional has the same ceiling (each singleton partition has at most the local dimension many rows).

For a direct check of saturation in the upper definition, take $j$ copies. At a site of dimension $d$ the probability of a Schur sector $\lambda$ is its dimension divided by $d^j$. The dimension is at most $(j+1)^{d^2}2^{jH_2(\lambda/j)}$: in the tableau count, a semistandard tableau is specified by its row counts of each letter and a standard tableau by its allocation of numbers to rows, with multinomial count bounded by the entropy estimate. There are at most $(j+1)^d$ shapes. Thus the total probability of entropy below $\log_2 d-\epsilon$ tends to zero. The singleton projections commute, so a union bound gives a nonzero joint projection with all entropies within $\epsilon$ of their maxima. Both functionals therefore give $2^3,2^6$, yielding only $m/n\le1$.

The support is free: any changed label changes every incident local string. For tightness multiply the ordered coefficients $(1,1,-2)$ or $(1,-1)$ by $4^j$ on label $j$ and sum the local contributions times the bits. Each local weight is injective since $2\sum_{i<j}4^i<4^j$, and total weight vanishes. A cut rank is two to the number of crossing labels, so a two-site cut has log rank $5$ or $10$, larger than the singleton $3$ or $6$, unlike a full diagonal.

**Three blocks.** Merge sites into three nonempty blocks of sizes $s_i$ and let $r$ count rainbow lines. Any three-site spectral price has pair distances $a_i+a_j$ for nonnegative arms by the triangle inequality. Write $c_i=s_i(7-s_i)$. The target binary price is $P=\sum c_i a_i$. An internal line costs zero, a two-block line costs one wire and has two crossing pairs, and a rainbow line costs at least $D_*(a)$ by Proposition 8.1. Thus twice the source price divided by the target price is at least
$$
1-\frac{2r}{(\sum c_i a_i)(\sum 1/a_i)}\ \ge\ 1-\frac{2r}{(\sum\sqrt{c_i})^2}.
$$
Zero arms give no correction. Equality is available at $a_i\propto1/\sqrt{c_i}$ by §2 and the same normalization and reduction-limit argument of §3 on three sites (scale $D_*(a)>0$). Hence this is the optimal spectral bound for that merging. It is also the merged supremum: below it every spectral comparison is strict for the chosen integer powers, so [M, §3.2] gives restrictions of all powers with bounded direct-copy overhead. A fixed number of extra source copies supplies the selector diagonal for those copies: crossing lines connect the blocks, and two spanning-tree wires give a common bit by equating indices at their meeting site. This overhead vanishes in the rate.

For sorted sizes $115,124,133,223$ the respective maximum rainbow counts are $1,2,3,4$ (exhaustive exact check in `verify.py`). The smallest bound is therefore $1-8/(\sqrt{12}+2\sqrt{10})^2$, strictly above $8/9$. With fewer blocks a nontrivial cut gives ratio one. The loss from merging does not occur for the common seven-ray price.
