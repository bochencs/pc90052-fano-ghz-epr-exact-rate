# Dependency audit: extracting motion, not an exponent

**Reference.** [M] OpenAI, *The matrix multiplication exponent is nine fourths*, November 24, 2026, [edition directory](https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026). PDF SHA-256: `ddde9ab7755596c6f0210c148985f9761f2c291582e4d0a045987ad1766e5a01`. Source locations below are relative to `build/`, omitting `.tex`. Numbers refer to the printed paper. This is a proof-dependency audit relative to [M], not independent verification of the theorems it imports.

**Logical substitution.** Fix a prime field $k=\mathbb F_p$ and $F=\bar k$. Suppose, for contradiction, that no family satisfies all three conditions preceding [M, Theorem 7.1]. Then every family satisfying conditions 1–2 and continuity at zero is constant. This replaces the rank contradiction at one point. Two later transfers to the algebraic closure must use the recovered conclusions, not the original conditional statements. Neither transfer needs a circuit or a quantitative rank saving. There is no inference from $\omega=9/4$ to motion.

## Occurrence ledger

The following lists source lines containing `\omega` or `9/4` in the manuscript body, including headings and expository passages. Repeated occurrences on one line are grouped. The PDF contents, running titles and bibliography introduce no proof steps. Cross-references and hypotheses stated in words are treated in the tables below.

| Source lines | Role |
|---|---|
| `main` 10,13; `intro` 7,14,17,25,30,32,58,59,60,65,96,155,190; `history` 20,24,32,52 | Abstract, results, motivation and prior bounds. Not inputs to compression. |
| `obstruction` 7,29,68,81 | Overview, Theorem 2.1 hypothesis, Proposition 2.3 conclusion and contradiction assumption. Reuse (2.1) and the iteration, not the assumption. |
| `obstruction` 150,154,157,179; `consequences` 8,13,24,28,41,58,72 | Lemma 2.5 and numerical consequences; not needed to force motion. Corollary 1.2 is used separately for achievability. |
| `motion` 1,7,54,435; `boundary` 9,211 | Title, motivation, Theorem 7.1 statement and concluding rank arithmetic. Stop before deducing rank. |
| `contact` 701,703,714 | Upper bound and maximizing-point corollary **after** the tripod proof. Corollary 11.1 uses Corollary 1.2; neither is an input to Proposition 8.1. |
| `sync` 34,138,140 | Theorem 12.1 hypothesis and sole local contradiction using it. Replace as below. |
| `sphere` 16,47,102,334; `incidence` 42 | Standing convention and statements of 14.1, 14.2, 14.4, 15.1. Corollaries 14.3 and 15.2 inherit assumptions in words. |
| `sorting` 6,22,37,88,107,527 | Motivation, Theorem 16.1, Part II convention, Lemma 17.1, transfer to closure, Proposition 18.1. Replace line 107 by incidence over $F$. |
| `local` 24; `local-plant` 221 | Lemma 19.1 and the comparison preceding the proof of (20.4). Use Corollary 14.4 over $F$. |
| `rounds` 18; `shaving` 42,126 | Part IV convention, Theorem 2.1 proof setup, final recap. End at (2.1) and contradict (2.2) directly. |

## Synchronization and the two sphere consequences

| Location | Inputs, operation and hypothesis check |
|---|---|
| §3.1–3.2, (3.1) | $H=D\log\phi$ in natural units; scale depends on finite placement. Transport, closed price sublevels, CAT(0) completion, convexity, joint scalar extension and strict comparison are general inputs. No numerical multiplication hypothesis. |
| §4, Lemma 4.1, Theorem 2.2 | Independent list-volume obstruction, including the field cases of §4. Applies uniformly to $1\le t\le2^w$; it is not proved using Theorem 2.1 or Proposition 2.3. |
| §5, Theorem 5.1, Lemmas 5.2–5.3 | Price extension by product tests, geodesic comparisons and pinning. Separate opening lists permit a joint minimizing realization; coincident parameters identify their sites. No exponent premise. |
| §6, Theorem 6.1, Lemma 6.2 (`valued` 207–235) | Gauss lift and star for ordinary or assisted tests. Specialization, invariance under integral translation and the first star inequality suffice; the degree upper bound is not an exponent saving. |
| §12, Theorem 12.1, (12.1), `sync` 33–89 | One nonzero univariate family first; translation in the fresh residue variable preserves the generic assisted price. Pins at fixed multiplier have equal minima. The reference to 7.1 here describes its **hypotheses**. |
| (12.2), `sync` 93–115 | For every fixed opening and test, at each finite power use permutation invariance, translation and Lemma 6.2 on a polynomial with disjoint opening lists. Constants cancel in the weighted difference. Pass to the pin limit. No claim of polynomial dependence of the minimizing sites. |
| p. 45, (5.2), (5.6), `sync` 117–140 | Common nonzero reduction bounds price differences by $D\log(1+\exp((C-\nu(z))/D))$. The squared-distance sum times $2c_D$ is at most the multiplier times that bound. Continuity is at **fixed** multiplier. Delete the conclusion via 7.1 and 2.4: nonconstancy now contradicts no motion directly. Lemma 2.4 is not used elsewhere in this chain. |
| pp. 45–46, `sync` 141–198 | Transport at distance zero for valued tensors, bounded penalties, multiplier to infinity; then independent shifts, fixed closure, Gauss estimate (6.1), depth to zero. Cyclic regrouping and superadditivity, then polynomial interpolation. No strict comparison to rank. |
| Corollary 12.2, `sync` 200–246 | Repetition tests powers; recovered synchronization permits independent parameters. Apply Theorem 5.1. Clear denominators on a dense open, then use openness of strict violations for fixed closures. This rational-family clause is essential. |
| §13, Proposition 13.1, Lemmas 13.2–13.3 | Fusion, dimension growth and surjectivity at controlled width, including positive characteristic. These precede the use of common openings and have no strict-saving premise. |
| Lemma 14.2, (14.7), `sphere` 101–156 | Use recovered 12.2 for **one** new site simultaneous in energies and regular position. Bound joint closures at the shared position by principal parts and fusion. Counting intermediate energies costs $O_{k,R}(mD\log(2N))$ for $m$ factors; here $k$ counts marks. |
| Theorem 14.1, (14.1)–(14.10) | Transport and squares give the upper estimate. Probe at $g$ near $N\log(2N)$, use (14.8)–(14.9) and 14.2 to recover a wire. Projection using 5.2 gives (14.10); compare consecutive scales and sum to obtain (14.4), then (14.6) gives (14.5). Uniform for bounded scale and penalties in compact positive intervals. |
| Corollary 14.3, (14.11) | Smooth weighted distances with fixed positive smoothing, choose twice the penalty equal to smoothed distance divided by cap. Widths stay strictly inside caps. First take $N$ large, then remove smoothing. |
| Corollary 14.4, `sphere` 333–355 | Direct sum of all admissible nonzero energies gives one supply independently of placement. Polynomial summand count costs $O(D\log(2N))$ at fixed caps and marks. Uniformity is needed in §20. |
| Theorem 15.1, (15.1)–(15.4) | Project at a noncollision parameter. Set $\lambda_i=1/(2a_i)$ in (14.5) to get (15.3). Proposition 13.1 and one separating functional give the joint order bound (15.4); the $\sqrt N$ loss dominates logarithmic summation and vanishes after division by $N$. Transport and first variation bound each fiber; remove singletons from (15.2). |
| Corollary 15.2 | Affine incidence estimates from 15.1; §17 uses also the unit-mass argument in its proof. No further input from synchronization. |

## From incidence and uniform comparison to contradiction

| Location | Inputs, operation and hypothesis check |
|---|---|
| Theorem 16.1, §16.2 | Two conclusions to be proved in §§17–18, not premises for the incidence argument. Wide records allow any positive overhead exponent; ordinary width needs some $1<p<2$. |
| Lemma 16.2, §16.1 | Only ordinary sorting over the fixed base field is assumed. Sorting batched addresses for $K$-valued tables costs $O(2^u s(1+u)^{p-1})$ independently of $K$ and table entries. |
| Lemma 17.1, `sorting` 87–159 | Drop $\omega_{\bar k}\le\omega_k$ as a route to 15.1. Realize finite joint distances over $F$ by §3.2, take pointed limit over finite subsets; the complete isometric image is convex and preserves barycenters. Apply affine and projected projective estimates there. The same $F$ serves every finite extension of $k$. |
| Lemmas 17.2–17.3 | Uniform displacement from the two incidence estimates, then finite detection via a limit of orbit tests. No new field or algorithm assumption. |
| Proposition 18.1, §18.1 | Finite detection produces failed price tests. The strict local margins come from perturbation, compactness and strict spectral comparison on fixed formats. They are not a prescribed rank saving. |
| §18.2, end of `sorting` 928–954 | Local transports give wide sorting, then packing, radix passes and tagged verification give $p=2-1/(2a)$ with $a>1$. This proves both parts of 16.1 under the replacement. |
| §19, Lemmas 19.1–19.2 | 19.1 is the goal of §§19–22. Keep finite base, fixed degree and arity parameters, sufficiently large fixed $D$, then large $T$ and the extension requirements. Seam transposition is algebraic, independent of 19.1. |
| §20, Lemma 20.1, (20.1)–(20.3) | Species, auxiliary marks and positive rounded entropy grid vectors produce the joint demand and leg bounds. No exponent estimate enters the grid. |
| (20.4), `local-plant` 213–241 | Replace line 221 by availability of 14.4 over $F$. At $N=b$ caps are $c_0\sqrt C\,u_i$. Normalized demand costs at most $b(\log2)M_u$; supply costs $b(c_0\sqrt C\,M_u+o(1))$. The diagonal gives $M_u\ge\min u_i>0$. Choose $c_0\sqrt C>2\log2$. At fixed $D$ the grids and possible positions are finite (Frobenius permutes a finite field). Uniformity gives strict comparison over the field of definition by §3.2, with copy constant independent of type multiplicity. |
| §§21–22, (21.1)–(21.2), (22.1) | Reconstruct by fusion, transpose through seams and account for energy drop and arities. The selectors from (20.4) are shared per type. Frozen/core bounds and label accounting finish 19.1. No repeated payment depending on the multiplication exponent. |
| §23, Lemma 23.1, (23.1)–(23.3) | Set up the common graph, loads and macro invariants. The required inequality is $1-\delta>(1+\delta)(p-1)$ with **sorting** exponent $p$. |
| §24, Lemmas 24.1–24.2, (24.1)–(24.2) | Separate strict margin: on the six-site array both demanded distances cannot equal twice the greatest permitted distance, by uniqueness of midpoints. Compactness gives $\lambda_*<2$; §3.2 supplies the wiring identity. Rounding and tree selectors give 24.2. Wide sorting pays for reset in 24.1. No matrix multiplication bound here. |
| §25, (25.1)–(25.6) | Invoke 19.1 with arity exponent 10, then core-width reduction. Charge frozen arities and floors, iterate rounds, preserve short descriptions and named exterior bits. Per macro $\log_2 r=O((\log h)^2)$ uniformly. |
| §26, Lemma 26.1, (26.1)–(26.2) | Wide sorting from 16.1 realizes the transcript; budgeting its volume completes 23.1. The use of sorting here is not a proof of sorting. |
| §27, Lemma 27.1, Theorem 2.1, (27.1) | Put $\rho=p-1<1$. Choose $\delta$ first, small $A$ then smaller $\beta$ so $b_*=\beta+(1+\delta)A<1/2$, $\rho b_*<\eta/2$, $\Delta=(1-\delta)A-\rho b_*>0$. Use fixed many macros, one extension of degree $O(\log h)$, 16.2 and descent costing $h^{o(1)}$. Thus $\log_2 d\le h^{b_*}+O_J((\log h)^2)=o(h)$ and $\gamma=\Delta/2$ works in (2.1). No uniform sorting constants over growing fields are needed. |
| §2.2, Proposition 2.3 proof, Theorem 2.2 | Keep $n=2w\,2^w$ fixed throughout the iteration, not the growing exterior count. Uniform replication and a fixed number of iterations keep size below $n^{1.05}$ and final multiplicity below $2^w$. Volume and size differ by a constant factor. Contradiction with (2.2) proves motion, **not** by taking the converse of 7.1. |

## The common point and the rate

| Location | Check |
|---|---|
| §§7.1–7.2, (7.1)–(7.4) | Shrink to a bounded nonconstant orbit. Lemma 5.2 extends tests to the hull. The projection at a negative derivative of distance to fixed sets is permutation invariant. The rational substitution at threshold gives generic leaf distances; zero and outer slopes cancel, forcing equality at every unit residue. No chosen triple yet. |
| §7.3, (7.5)–(7.6) | Midpoint comparison identifies paths and gives the minimum formula, also at negative depths. A common far leaf permits harmonic depths. The two specializations at radius zero and signed convex extension concern prices, not continuity of the moving centers in the residue topology. |
| §7.4, Figures 3–4, (7.7)–(7.8) | Only distinct residues are needed. The outer point at depth $\lambda-2R$ has branch depth $-R$ and radius $\lambda$. Contract by $\ell/\lambda$ for $\ell\le R$; order of limits $\ell,R,\lambda$. The spare end contributes $d_0$, not zero. |
| Proposition 8.1, §§9–11 | First assertion needs only distances and algebraic closure; rigidity needs homogeneous infinite rays. The profile, contraction and equality propagation precede the numerical upper-bound discussion at the end of §11. |
| §8.1, Lemma 8.2 | The rectangular near-linear rank input follows there from the first tripod inequality and §3.2. The decoder gives **unbounded** fourth powers, sufficient for the fixed-placement comparison. No use of Corollary 11.1. |
| §8.2 | Two outer labels each have log weight $1/2$, inner wire $1/4$. Residual wire crosses $AC$, not a short edge. Ordinary-sum overhead is constant before normalization by $\log N$. First $N$ grows, then depth shrinks at fixed aspect, then the long arm grows, then decoder error vanishes. The three retained rays never change. |
| §3 and §8.2 | Convexity makes the one-sided rescaled price limit unique on each fixed placement. One limit realizes all rays. Divide by the limiting **full** label rate before exponentiating. The lower and upper bounds on this denominator are uniform in the prime. |
| §2.3, Lemma 2.5 versus the reduction in `Proof.md` | Only the elementary specialization idea is relevant. No algorithm or exponent transfer is needed: a single restriction is a finite polynomial identity. For the separate global point, invert all nonzero entries in each finite set; use one common ultrafilter. |
| §1, Corollary 1.2 | Exact asymptotic rank at base side two gives the independent-line construction. Border rank alone would not justify the stated finite maps. |

The finite verifier addresses the combinatorics and algebra, not the analytic or network theorems of [M].

## Source cross-reference index

The occurrence ledger above matches all 62 source lines found by the two literal searches. For the main numbered dependencies below, the index includes definitions and all explicit TeX label references, including forward references and recaps, which are not necessarily logical dependencies. Parentheses denote equations.

| Item | Label | Source lines |
|---|---|---|
| 1.2 | `cor:tight` | `consequences` 6,44,57,73; `contact` 713; `intro` 56 |
| 2.1 | `thm:shaving` | `intro` 122,263; `obstruction` 28,41,64,82; `shaving` 41 |
| (2.1) | `eq:shave` | `obstruction` 35,88; `shaving` 119 |
| 2.2 | `thm:many` | `intro` 112,239; `list` 5,205; `obstruction` 53,62,103; `shaving` 122 |
| (2.2) | `eq:many` | `list` 125; `obstruction` 56,105 |
| 2.4 | `lem:bilinearize` | `consequences` 12,27,77; `intro` 68; `obstruction` 113,155; `sync` 139 |
| 6.2 | `lem:star` | `motion` 46; `sync` 67,75,111; `valued` 8,207 |
| 7.1 | `thm:motion` | `boundary` 211; `motion` 53; `sync` 89,110,138 |
| (7.1) | `eq:motion-star` | `motion` 37,103,159,179,416 |
| (7.6) | `eq:motion-tree` | `motion` 231,275,406 |
| (7.7) | `eq:motion-fourstar` | `motion` 417 |
| 8.1 | `prop:tripod` | `boundary` 15,164,209; `contact` 424,590,685; `intro` 197 |
| 8.2 | `lem:secondary` | `boundary` 68,167,180 |
| 12.1 | `thm:sync` | `sync` 33,201,220 |
| (12.2) | `eq:sync-pinned-prices` | `sync` 93,106 |
| 12.2 | `cor:sharedprice` | `sphere` 117; `sync` 200,243 |
| 14.1 | `thm:sphere` | `incidence` 69; `sphere` 22,46,80,160,287 |
| 14.2 | `lem:sphere-added` | `sphere` 101,181 |
| 14.3 | `cor:sphere-caps` | `sphere` 17,286,327,351 |
| 14.4 | `cor:universal` | `local-plant` 228; `local` 81; `sphere` 333 |
| 15.1 | `thm:incidence` | `incidence` 41,162; `sorting` 108,147 |
| (15.3) | `eq:inc-saturation` | `incidence` 71,107,138 |
| 15.2 | `cor:inc-link` | `incidence` 161; `sorting` 125 |
| 16.1 | `thm:sort` | `assembly` 44,131; `core-width` 30,361; `lookup` 10; `shaving` 44; `sorting` 21,42,954 |
| 16.2 | `lem:batch-table` | `lookup` 9; `rounds` 7; `shaving` 7,100 |
| 17.1 | `lem:sort-inc` | `sorting` 87,236,257,297,460 |
| 18.1 | `prop:sort-protocol` | `sorting` 526,722,730 |
| 19.1 | `lem:local` | `assembly` 208; `local-plant` 57; `local` 9,23,322,367; `round-iteration` 62,85; `rounds` 3,32,183,208,229,231,344 |
| (20.4) | `eq:plant-comparison` | `local-plant` 213,239,244 |
| 23.1 | `lem:macro` | `assembly` 337; `rounds` 27,49,93; `shaving` 3,56,79 |
| 24.1 | `lem:core-width` | `core-width` 28,375; `rounds` 183,253,257 |
| 26.1 | `lem:fixed-transcript` | `assembly` 39,150,321 |
| 27.1 | `lem:table-descent` | `shaving` 10,109 |
| (27.1) | `eq:shaving-margins` | `shaving` 50 |
