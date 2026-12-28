# Notes on Problem 916

## Submissions of others and other solutions (28 December; repositories read before the proof, the submission site after the numerical check and before writing)
- Problem page of the site for 916: "nobody has sent us an attempt yet". The list of submissions by problem has no entry for 916. There is no working report for 916 (404). So no submission can contain the result.
- plasma-ai/erdos, page E0916: one claim (Thomassen 1974), and the remark that 2n−2 is exact because of the cockades with 2n−3 edges. No statement on the number of centres.
- TWildberger/erdos-916-thomassen-wheel (Lean, 20 December 2026; one branch; public build of 20 December successful): the induction hypothesis `IndHypFull` contains "4 good vertices for e ≥ 2n−2" and "5 good vertices for e ≥ 2n−1, n ≥ 5". These are our cases h = 3 and h = 4. They were found AFTER the question had been asked here and BEFORE the proof; the result was then restricted to h ≥ 5 and the two cases are cited. Nothing there for more edges, and no statement on equality.
- plby/lean-proofs (Erdos916, 67 files), Mizar77/jsp-000760-lean, rjwalters/lean-genius: formalizations of the 1974 theorem; Mizar77 also the cockade classification. The lists of theorems of four files of the first and the README of the second were read. In the first, `AHTConnectivity.lean` defines wheel centres and "almost wheel-free" graphs (at most two centres, of degree 3), after Aboulker, Havet and Trotignon, arXiv 1309.2113; no bound on edges by the number of centres.
- PalomarArchive has a copy of the Wildberger repository.

- Second look-up at 05:02, just before READY: again no entry in the list of submissions, no attempt on the problem page, no working report. The three main DataCite queries were repeated with nothing new. OpenAlex answered 429 both times, so it has not been searched.

## Queries
GitHub: ghprior.sh 916; ghname.sh with "wheel cycle three neighbours", "thomassen wheel", "thomassen 1974", "watkins mesner", "rigidity circuit wheel", "special K4 subdivision", "K4 subdivision", "wheel-free graphs", "wheel centres", "vertices three neighbors cycle edges", "vertices on cycle edges extremal", "erdos 916"; ghtree.py 916. proofs/ of lefttosolve2/open-math-agents and problems/ of dotcsv/ErdosProblems: nothing on 916.
DataCite (prior.py, OpenAlex answered 429 each time): "Erdős Problem 916", "916 AND Erdős", "cycle vertex three neighbours special K4 subdivision", "semi-topological wheel extremal", "rigidity circuit cycle three neighbours degree three vertex", "number of vertices with three neighbours on a cycle 2n-2 edges", "wheel-free graphs", "topological wheel subdivision edges extremal", "cycle through three neighbours of a vertex", "graphs with few wheels hubs edges". ztitle.py 916: nothing.
Web: two searches. Closest: E. Horev, Extremal graphs without a semi-topological wheel (J. Graph Theory 2011; abstract only): edges of graphs without a vertex with r neighbours on a cycle, not the number of such vertices. Not cited in the text because only the abstract was seen.

Added by the referee: 19 short GitHub queries, about 30 DataCite queries, 5 Crossref queries, 6 web searches, and the titles of the 9 papers that cite Thomassen 1974 in Semantic Scholar. Found: P. Aboulker, F. Havet, N. Trotignon, On wheel-free graphs, arXiv 1309.2113 (the same set of centres, called W(G); Section 4 read by us afterwards), P. Aboulker, Excluding 4-wheels, arXiv 1202.3549 (centres with four spokes), Horev and Lomonosov, doi:10.1002/jgt.21642 (more spokes, seen by the referee in search summaries only). None has a bound on the number of edges by the number of centres.

## How it went
- Small cases with geng: the largest number of edges for exactly h centres is 2n−3+C(h−2,2) for h ≥ 4, n ≤ 8. For h ≥ 5 the centres of the extremal graphs form a clique, for h = 4 they need not.
- A first plan used the theorem of Watkins and Mesner in full (three types of separations). It turned out that one separation with 1 ≤ i ≤ h−3 centres on one side is enough, so only the sets K_i of Lemma 4 are needed.
- The case h = 3 (Thomassen's theorem with 4 centres) does not follow from the same count: there i(h−2−i) = 0. I sketched a separate argument for h = 3 and h = 4 and did not finish it. So Theorem K is cited.

## Doubts
- Dependence on a Lean repository for h = 3, 4. The sources were searched for sorry, admit, axiom, native_decide and similar: none. The repository was not rebuilt here (3 to 9 GB of free disk on the shared machines, judged too little). Independent support: all graphs with at most 10 vertices.
- Thomassen's paper was not opened; it is cited through the plasma-ai page, which quotes the theorem.

## Review before publication
A second Claude agent read the whole proof, rederived every step, wrote its own programs (all graphs with 2 to 9 vertices, a local search with up to 15 vertices, all connected 4-regular graphs with up to 12 vertices) and found no error and no gap, given Theorem K. This is not a review by a human. Changes made after it:
- The paper of Aboulker, Havet and Trotignon is cited for the set of centres.
- Several sentences were made exact: what was known for 4 and 5 centres, the cockades (n ≥ 3), the outline of the proof, what the programs test, what was read of the Lean repository.
- A sentence on the axiom report of the Lean repository was added.
- `check_lemmas.py`: one control line did not match its comment and was corrected; all connected 4-regular graphs with 12 vertices are now read, not a random quarter. The proof was not changed.
