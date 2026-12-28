# How many vertices have three neighbours on a cycle that avoids them? (Erdős Problem 916)

Graphs are finite and simple; n is the number of vertices, e(G) the number of edges. A vertex v of G is a **centre** of G if G − v contains a cycle through at least three neighbours of v. T(G) is the set of centres. If H is a subgraph of G, then T(H) ⊆ T(G).

## 1. What was known

Problem 916 asks whether every graph with n vertices and 2n−2 edges has a centre (n ≥ 4; for n = 2, 3 there is no such graph, for n = 1 the statement fails). C. Thomassen proved this (A minimal condition implying a special K₄-subdivision in a graph, Arch. Math. 25 (1974) 210–215, doi:10.1007/BF01238666) and showed that the graphs with n ≥ 3 vertices, 2n−3 edges and no centre are the (K₃, K₃,₃)-cockades (graphs built from copies of K₃ and K₃,₃ by identifying edges). I know his theorem through the page of plasma-ai/erdos on Problem 916 and through Lean formalizations, not from the paper itself.

T. Wildberger's Lean formalization (github.com/TWildberger/erdos-916-thomassen-wheel, 20 December 2026) proves more on the way. Its theorem `thomassen_ind` contains, for all finite graphs:

**Theorem K.** (a) If n ≥ 4 and e(G) ≥ 2n−2, then G has at least 4 centres. (b) If n ≥ 5 and e(G) ≥ 2n−1, then G has at least 5 centres.

Theorem K is used below and is not proved again here.

The set T(G) is not new. P. Aboulker, F. Havet and N. Trotignon (On wheel-free graphs, arXiv 1309.2113, Section 4) call it W(G) and study the graphs in which it is empty, one vertex of degree 3, or two adjacent vertices of degree 3. They also show that every vertex of a 4-connected graph is a centre (Lemma 4.3 there). I saw no bound on the number of edges in terms of the number of centres in their paper.

## 2. Result

Put c(h) = 0 for 0 ≤ h ≤ 3 and c(h) = C(h−2, 2) = (h−2)(h−3)/2 for h ≥ 3, and f(n,h) = 2n − 3 + c(h).

**Theorem.** Let h ≥ 5 and let G be a graph with n ≥ 2 vertices and at most h centres. Then
e(G) ≤ f(n,h) = 2n + h(h−5)/2.
If equality holds, then G has exactly h centres and they form a complete graph K_h. For every n ≥ h equality occurs.

**Corollary.** Let n ≥ 2 and 0 ≤ m ≤ C(n,2). The least number of centres of a graph with n vertices and m edges is 0 if m ≤ 2n−3, and otherwise it is the least h ≥ 4 with 2n − 3 + C(h−2, 2) ≥ m.

So 2n+1 edges force 6 centres, 2n+4 edges force 7, and in general 2n − 2 + C(h−2, 2) edges force h+1 centres, for every h ≥ 3 and n ≥ h+1. The cases h = 3, 4 are Theorem K; I have not found the cases h ≥ 5 or the statement on equality in the literature. For h = 4 the statement on equality is false: take two copies of K₄, identify an edge xy of one with an edge of the other, and delete xy. This graph has 6 vertices, 10 = f(6,4) edges and exactly 4 centres, which do not form a K₄.

*Equality occurs.* Take K_h with two of its vertices x, y, and join n−h new vertices to x and y only. The number of edges is C(h,2) + 2(n−h) = f(n,h). Vertices of degree 2 are not centres.

*Proof of the corollary.* Let m ≥ 2n−2 (so n ≥ 4) and let h be as described; h ≤ n because f(n,n) = C(n,2). A graph with at most h−1 centres has at most f(n,h−1) < m edges, by the theorem or by (B) below. Conversely, delete edges from the example with f(n,h) edges. For m ≤ 2n−3 take a subgraph of the example K₂ plus n−2 vertices joined to both its ends; it has no centre, because no vertex other than these two ends has degree above 2, and deleting an end leaves no cycle. ∎

## 3. Conventions and reductions

Arithmetic: c is non-decreasing, c(h) − c(h−1) = h−3 for h ≥ 3, and f(n,n) = C(n,2) for n ≥ 3.

**(B)** Theorem K says: a graph with n ≥ 2 vertices and at most h centres has at most f(n,h) edges if h ≤ 4. (For n ≤ 3 this is e ≤ C(n,2) ≤ 2n−3; for n = 4 and h = 4 it is e ≤ 6.)

**It suffices to prove (E):** *if h ≥ 5, |T(G)| ≤ h and e(G) = f(n,h), then T(G) is a clique with h vertices.* Suppose (E) holds for n and h, but G has at most h centres and more than f(n,h) edges. Let G′ be a spanning subgraph with f(n,h) edges. By (E), T(G′) is a clique with h vertices, so T(G′) = T(G). Let f₀ be an edge inside T(G) and g an edge of G not in G′. The graph G″ = G′ − f₀ + g also has f(n,h) edges and T(G″) ⊆ T(G), so by (E) T(G″) = T(G) is a clique of G″. But f₀ is not in G″, a contradiction.

We prove (E) by induction on n and, for fixed n, on h. So the whole theorem may be used for all smaller n, and for the same n and smaller h ≥ 5. Together with (B): *a graph with n′ < n vertices, n′ ≥ 2, and at most k centres has at most f(n′,k) edges, for every k ≥ 0*; we call this (B) as well.

Let G be a counterexample to (E), T = T(G). Then |T| = h, because otherwise e(G) ≤ f(n,h−1) < f(n,h). Moreover n ≥ h+1: for n ≤ h we have f(n,h) ≥ C(n,2), with equality only for n = h, and then G = K_h. So n ≥ 6.

For X ⊆ V let ρ(X) be the number of edges with at least one end in X.

**(★)** *If X ≠ ∅ and |V∖X| ≥ 2, then ρ(X) ≥ 2|X| + 1.* Otherwise G − X has at least f(n,h) − 2|X| = f(n−|X|,h) edges and at most h centres. By induction T(G−X) is a clique with h vertices. It is contained in T, so it is T, and T is a clique of G, a contradiction.

In particular all degrees are at least 3.

## 4. G is 3-connected

**No separation of order at most 1.** Suppose G is the union of two induced subgraphs G₁, G₂ with at most one common vertex, each with a vertex outside the other. Since all degrees are at least 3, both have at least 4 vertices. Let t_j = |T(G_j)|. Then t_j ≤ h and t₁+t₂ ≤ h+1, and by (B) e(G) ≤ 2(n+1) − 6 + c(t₁) + c(t₂). If one of the t_j is at most 3, then c(t₁)+c(t₂) ≤ c(h). If both are at least 4, then c(t₁)+c(t₂) ≤ C(t₁+t₂−4, 2) ≤ C(h−3, 2) ≤ c(h). So e(G) ≤ 2n−4+c(h) < f(n,h), a contradiction.

**No separation of order 2.** Suppose V = X₁ ∪ X₂ ∪ {x,y} is a partition, X₁, X₂ ≠ ∅, without edges between X₁ and X₂. Let V_j = X_j ∪ {x,y}, n_j = |V_j|, G_j⁺ = G[V_j] + xy, i_j = |T ∩ X_j|, and ε = 1 if xy is an edge of G, ε = 0 otherwise. Since G is 2-connected, there is a path from x to y through X_{3−j}. Replacing xy by it turns cycles of G_j⁺ into cycles of G; hence T(G_j⁺) ⊆ (T∩X_j) ∪ {x,y}.

If i_j ≤ 1, then e(G_j⁺) ≤ 2n_j − 3 by (B), and ρ(X_j) = e(G_j⁺) − 1 ≤ 2|X_j|, against (★). So i₁, i₂ ≥ 2, and (B) gives e(G_j⁺) ≤ 2n_j − 3 + C(i_j, 2). With n₁+n₂ = n+2 and the identity C(p+2,2) + C(q+2,2) = C(p+q+2, 2) + 1 − pq,

e(G) = e(G₁⁺) + e(G₂⁺) − 2 + ε ≤ 2n − 4 + ε + C(i₁+i₂−2, 2) + 1 − (i₁−2)(i₂−2).  (1)

If i₁+i₂ ≤ h−1, the right side is at most 2n − 2 + C(h−3, 2) = 2n − 2 + c(h) − (h−3) < f(n,h), since h ≥ 5. So i₁+i₂ = h, and x, y are not centres of G.

*Case ε = 1.* The centres of G[V_j] are centres of G, so they lie in X_j, and G[V_j] has at most i_j ≤ h−2 centres. By (B), e(G) = e(G[V₁]) + e(G[V₂]) − 1 ≤ 2n − 3 + c(i₁) + c(i₂). If one i_j ≤ 3, then c(i₁)+c(i₂) ≤ c(h−2) < c(h); otherwise c(i₁)+c(i₂) ≤ C(h−4, 2) < c(h). Contradiction.

*Case ε = 0.* Now (1) reads e(G) ≤ f(n,h) − (i₁−2)(i₂−2), so there is equality everywhere, and one of the i_j is 2, say i₂ = 2 and i₁ = h−2. Then G₁⁺ has f(n₁,h) edges and at most h centres. By induction (T∩X₁) ∪ {x,y} is a clique of G₁⁺ with h vertices. So in G the vertex x is adjacent to all h−2 ≥ 3 vertices of the clique T∩X₁. This clique contains a triangle, so x is a centre of G, a contradiction. ∎

## 5. Vertices of degree 3 that are not centres

Let t ∈ T. The graph G − t has at most h−1 centres, so by (B) d(t) ≥ f(n,h) − f(n−1,h−1) = 2 + (h−3) = h−1. Therefore

Σ_{v∉T} (4 − d(v)) = 4n − 2f(n,h) + Σ_{t∈T} (d(t) − 4) = Σ_{t∈T} (d(t) − (h−1)) ≥ 0,  (2)

because 4n − 2f(n,h) = 6 − (h−2)(h−3) = −h(h−5). Let D be the set of vertices of degree 3 that are not in T.

**Lemma 1.** Let H be a 2-connected graph with three distinct vertices a, b, b′ that do not lie on a common cycle, and let C be a cycle of H through b and b′. Then there is a set X with a ∈ X, H[X] connected, X ∩ C = ∅ and |N_H(X)| = 2.

*Proof.* The vertices b, b′ divide C into two arcs, both taken with their ends b, b′. Suppose there were three paths from a to C which share only a and end in three different vertices of C. Two of these ends lie in the same arc. Replace the part of the arc between them by the two paths through a. The result is a cycle through a, b, b′, a contradiction. So by Menger's theorem there is a set S of at most two vertices, a ∉ S, that meets every path from a to C. Let X be the component of H − S that contains a. Then X ∩ C = ∅ and N_H(X) ⊆ S. Since |C| ≥ 3, there is a vertex outside X ∪ S, so |N_H(X)| = 2 because H is 2-connected. ∎

**Lemma 2.** D is not empty.

*Proof.* Suppose D = ∅. By (2) all vertices outside T have degree 4 and all vertices of T have degree h−1.

Let h ≥ 6. For t ∈ T the graph G − t has f(n−1,h−1) edges and at most h−1 centres. By induction its centres form a clique with h−1 vertices, which is T∖{t}. Any two vertices of T lie in T∖{t} for some t ∈ T, so T is a clique, a contradiction.

Let h = 5. Then G is 4-regular, 3-connected, |T| = 5 and n ≥ 6. For a set L write N(L) for the set of vertices outside L with a neighbour in L. Call L ≠ ∅ a *fragment* if |N(L)| = 3 and V∖(L∪N(L)) ≠ ∅. By 3-connectivity, V∖(L∪N(L)) is then a fragment with the same neighbourhood N(L). Call a fragment *marked* if N(L) contains a vertex that is not a centre.

(i) *Every vertex w ∉ T lies in N(L) for some fragment L.* G − w is 2-connected, and w has three neighbours a, b, b′, which lie on no common cycle of G − w. Some cycle C of G − w contains b and b′. Take X from Lemma 1. Then N(X) ⊆ N_{G−w}(X) ∪ {w}, and there is a vertex outside X ∪ N(X), because |C| ≥ 3 and X∩C = ∅. By 3-connectivity N(X) has 3 elements, so w ∈ N(X).

(ii) *A marked fragment L has at least 3 vertices.* |L| = 1 is impossible since degrees are 4. Let L = {s,t}, N(L) = {w,p,q}, w ∉ T. As all degrees are 4, s and t are adjacent and both are adjacent to w, p and q. Let R = V∖(L∪N(L)); w has a neighbour b ∈ R. In the 2-connected graph G − w there are two paths from b to {p,q} that share only b. They stay in R until they reach p and q. Together with p s t q they form a cycle through the neighbours s, t, b of w. So w is a centre, a contradiction.

(iii) *A marked fragment L that contains no smaller marked fragment is contained in T.* Suppose w′ ∈ L∖T. By (i) there is a fragment L′ with w′ ∈ S′ := N(L′). Let S = N(L), R = V∖(L∪S), R′ = V∖(L′∪S′). The sets L, R, L′, R′ are marked fragments. Let A be L′ or R′ and let Ā be the other one. The neighbours of L∩A lie in Q := (S∩A) ∪ (S∩S′) ∪ (L∩S′), those of R∩Ā lie in Q̄ := (S∩Ā) ∪ (S∩S′) ∪ (R∩S′), and |Q| + |Q̄| = |S| + |S′| = 6. Suppose L∩A ≠ ∅. If |Q| ≤ 3, then by 3-connectivity N(L∩A) = Q contains w′, so L∩A is a marked fragment properly contained in L, a contradiction. So |Q| ≥ 4, |Q̄| ≤ 2, and by 3-connectivity R∩Ā = ∅. This gives three cases.
 – L∩L′ and L∩R′ are not empty. Then R∩R′ = R∩L′ = ∅, so R ⊆ S′∖{w′} has at most two vertices, against (ii).
 – Exactly one is not empty, say L∩A ≠ ∅ = L∩Ā. Then R∩Ā = ∅, so Ā ⊆ S, and Ā = S by (ii). So S∩A = S∩S′ = ∅ and Q = L∩S′ has at most 3 elements, a contradiction to |Q| ≥ 4.
 – Both are empty. Then L ⊆ S′, so L = S′ by (ii), and R∩S′ = S∩S′ = ∅. R meets L′ or R′, say A. The neighbours of R∩A lie in S∩A, so |S∩A| ≥ 3 and S ⊆ A. Then Ā ⊆ R, because Ā is disjoint from S, and from L = S′. But N(Ā) = S′ = L, while R has no neighbour in L, a contradiction.

Since n > 5, some vertex is not in T; by (i) there is a marked fragment L, and R = V∖(L∪N(L)) is a marked fragment too. Each of L and R contains a marked fragment that is minimal under inclusion. By (iii) and (ii) these are two disjoint subsets of T with at least 3 vertices each. So |T| ≥ 6, a contradiction. ∎

**Lemma 3.** D contains a vertex v with at most one neighbour in D.

*Proof.* If G[D] contained a cycle with vertex set Z, then ρ(Z) = 3|Z| − e(G[Z]) ≤ 2|Z|, against (★), since V∖Z contains T. So G[D] is a forest, and it is not empty by Lemma 2. ∎

## 6. The sets K₁, K₂, K₃

Fix v from Lemma 3, let a₁, a₂, a₃ be its neighbours and H = G − v. H is 2-connected and, as v is not a centre, no cycle of H contains a₁, a₂ and a₃. Let 𝒦_i be the family of all X ⊆ V(H) with X ∩ {a₁,a₂,a₃} = {a_i}, H[X] connected and |N_H(X)| = 2.

**Lemma 4.** 𝒦_i has a least element K_i under inclusion. K_i is disjoint from every cycle of H through the two other a_j. The sets K₁, K₂, K₃ are pairwise disjoint.

*Proof.* If C is a cycle of H through the two other a_j, then Lemma 1 gives an element of 𝒦_i that is disjoint from C. Such cycles exist, so 𝒦_i ≠ ∅.

If U ⊆ V(H) is not empty and leaves out at least two vertices of H, then |N_H(U)| ≥ 2, because H is 2-connected. Let X, Y ∈ 𝒦_i. As |N_H(X∩Y)| + |N_H(X∪Y)| ≤ |N_H(X)| + |N_H(Y)| = 4 and X∪Y leaves out two of the a_j, we get |N_H(X∩Y)| ≤ 2. The component of H[X∩Y] that contains a_i also has at most, hence exactly, 2 neighbours, so it is in 𝒦_i. This proves that there is a least element K_i, and the second claim follows.

Suppose K₂∩K₃ ≠ ∅ (the other pairs are analogous). This set contains none of a₁, a₂, a₃, so v is neither in it nor adjacent to it, and 3-connectivity of G gives |N_H(K₂∩K₃)| ≥ 3. Hence |N_H(K₂∪K₃)| ≤ 1, so K₂∪K₃ leaves out only one vertex of H, which is a₁. Let C₂ and C₃ be cycles of H through a₁, a₂ and through a₁, a₃. By the second claim C₂∖{a₁} ⊆ K₂∖K₃ and C₃∖{a₁} ⊆ K₃∖K₂. So a₁ is a neighbour of K₂ and of K₃, and N_H(K₃) = {a₁, s} with s ∈ K₂∖K₃. Let L = K₂∖(K₃∪{s}); it is not empty, because K₂∖K₃ contains the at least two vertices of C₂∖{a₁}. No vertex of L has a neighbour in K₃, so N_H(L) ⊆ {a₁, s}. If a₂ ∈ L, then the component of H[L] containing a₂ is an element of 𝒦₂ properly contained in K₂, a contradiction. If a₂ ∉ L, then a₂ = s, L contains no a_j, and N_G(L) ⊆ {a₁, s} contradicts the 3-connectivity of G. ∎

From now on K is one of the K_i, a = a_i, N_H(K) = {u,w} and i = |T∩K|. So N_G(K) = {u,w,v}, the only edge from v to K is va, and v has exactly two neighbours outside K.

**Lemma 5.** Let y ∈ {u,v,w} have at least two neighbours outside K, and let y′, y″ be the other two elements of {u,v,w}. Then G − K contains a path from y′ to y″ through y. For y = v this always applies.

*Proof.* Otherwise there is a vertex s ≠ y of G−K such that the component Q of (G−K)−s that contains y contains neither y′ nor y″ (Menger; s may be y′ or y″). As y has a neighbour other than s in G−K, Q∖{y} ≠ ∅. The vertices of Q∖{y} have no neighbours in K, so N_G(Q∖{y}) ⊆ {y,s}, which contradicts 3-connectivity. ∎

Let P be the graph G[K∪{u,w}] + uw. The edges of G that meet K are the edges of P other than uw, and va. So ρ(K) = e(P).

**Lemma 6.** (a) T(P)∩K ⊆ T, and ρ(K) ≤ 2|K| + 1 + C(i, 2).
(b) If i = 0, then K = {a} and a ∈ D.

*Proof.* (a) By Lemma 5 for y = v, G−K contains a path from u to w. If a cycle of P uses uw, replace this edge by the path. So centres of P in K are centres of G. Then P has at most i+2 centres and |K|+2 vertices, and (B) gives e(P) ≤ 2(|K|+2) − 3 + c(i+2), where c(i+2) = C(i,2).

(b) Let i = 0. By (a) and (★), ρ(K) = 2|K|+1. The vertex u has at least two neighbours outside K: otherwise ρ(K∪{u}) ≤ ρ(K)+1 = 2|K∪{u}|, against (★). The same holds for w. So Lemma 5 applies to each of u, v, w.

Suppose |K| ≥ 2. Let M be the graph obtained from P by adding v and the edges va, vu, vw. It has |K|+3 vertices and 2|K|+4 = 2(|K|+3) − 2 edges, so it has at least 4 centres by Theorem K(a), and one of them, t, lies in K. Let C be a cycle of M − t through three neighbours of t. The neighbours of t in M are its neighbours in G. We replace the edges of C among uw, vu, vw, which need not be edges of G, and obtain a cycle of G − t that contains all vertices of C. Then t is a centre of G in K, a contradiction to i = 0. The cases:
 – C uses none of the three edges: C is a cycle of G.
 – C uses only uw: then v ∉ C, since v has only the neighbours a, u, w in M. Replace uw by a path from u to w in G−K.
 – C uses only vu: replace it by a path from v to u in G−K that avoids w; it is the first part of a path from v to w through u (Lemma 5). The case of vw is symmetric.
 – C uses exactly two of the edges, so a path y′ y y″ with {y,y′,y″} = {u,v,w}: replace it by a path in G−K from y′ to y″ through y (Lemma 5).
 – C is the triangle uvw. Then t is adjacent to v, so t = a, and a is adjacent to u and w. As |K| ≥ 2, there is a component Q of G[K∖{a}]. N_G(Q) ⊆ {a,u,w}, and there is equality by 3-connectivity. So there is a path from u to w with interior in Q. With the path from u to w through v in G−K (Lemma 5) it forms a cycle of G−a through u, v, w.

So |K| = 1 and K = {a}. The neighbours of a are among u, w, v, so a has degree 3, and a ∉ T since i = 0. ∎

## 7. End of the proof

By Lemma 6(b), each K_i without centres is {a_i} with a_i ∈ D. By the choice of v at most one a_i is in D. So at least two of the disjoint sets K₁, K₂, K₃ contain centres, and one of them, K, contains i centres with 1 ≤ i ≤ h/2. For h ≥ 5 the integer i then satisfies 1 ≤ i ≤ h−3.

The edges of G are those that meet K, the two other edges at v, and those of G − K − v. The last graph has n−|K|−1 ≥ 2 vertices (it contains u and w) and at most h−i centres. By Lemma 6(a) and (B)

e(G) ≤ 2|K| + 1 + C(i,2) + 2 + 2(n−|K|−1) − 3 + c(h−i) = 2n − 2 + C(i,2) + C(h−2−i, 2).

Since C(i,2) + C(h−2−i,2) = C(h−2,2) − i(h−2−i) and i(h−2−i) ≥ h−3 ≥ 2 for 1 ≤ i ≤ h−3, we get e(G) ≤ 2n − 4 + c(h) < f(n,h). This contradiction proves (E) and the theorem. ∎

## 8. What is computational

Nothing in the proof depends on a computer, except that Theorem K is taken from a Lean formalization, which I read but did not rebuild: the statement of `thomassen_ind`, its definitions, and a search of the sources for gaps (none found). The public build report of the repository lists the axioms of its main theorem `erdos_916` (only propext, Classical.choice and Quot.sound). The proof of `erdos_916` uses `thomassen_ind`, so this audit covers Theorem K.

Controls (`run_all.sh`):
- `centres.cpp` checks the theorem, the statement on equality and the corollary for all labelled graphs with 4 to 7 vertices. On all 12 005 168 graphs with 10 vertices, and all with 8 and 9, it was run with nauty's geng (logs in `logs/`). This also checks Theorem K for n ≤ 10. Two controls: equality occurs for every h with 4 ≤ h ≤ n, and the statement on equality fails for h = 4, n = 6.
- `check_lemmas.py` computes centres by another method and tests Lemmas 4, 5, 6 and the counts of Section 7 on 1860 random 3-connected graphs with 6 to 10 vertices that have a vertex of degree 3 which is not a centre, the steps (i)–(iii) of Lemma 2 on 150 random 3-connected graphs with 12 vertices made of three parts of three vertices and three further vertices (step (iii) applies to 60 of them; in the 3-connected 4-regular graphs with at most 12 vertices every vertex is a centre, so they do not test these steps), and the arithmetic for h < 80. In Lemma 6(b) the argument with M must fail for |K| = 1, and it does (for K₃,₃, for example).

## 9. Limits

Theorem K is cited, not proved. The extremal graphs are not described completely: the theorem gives the clique K_h on the centres, and the other n−h vertices then meet exactly 2(n−h) edges, but there are many ways to attach them. For graphs with 2n−2 edges and exactly 4 centres (h = 4) no description is given.
