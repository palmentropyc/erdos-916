# How many vertices have three neighbours on a cycle that avoids them? (Erdős Problem 916)

Problem 916 asks whether every graph with n vertices and 2n−2 edges contains a cycle and another vertex adjacent to three vertices of the cycle. Thomassen (1974) proved it for n ≥ 4 (for n = 2, 3 there is no such graph). Call such a vertex a centre.

Here: for every h ≥ 5, a graph with n vertices and at most h centres has at most 2n − 3 + C(h−2, 2) edges. This is sharp for every n ≥ h, and with equality the centres form a complete graph K_h. With the cases h = 3, 4, which are in the Lean formalization of Thomassen's theorem by T. Wildberger (December 2026) and are used in the proof, this gives the least number of centres for every number of vertices and edges.

- `PROOF.md` – statements and the proof by hand.
- `centres.cpp` – checks the theorem on all graphs with few vertices, with controls.
- `check_lemmas.py` – tests the lemmas on random graphs, with another method to find centres. `reg4.g6` is the list of connected 4-regular graphs with 6 to 12 vertices, made with nauty.
- `run_all.sh` – runs both (a C++ compiler and Python 3 without packages; about 15 seconds).
- `logs/` – output, also of the runs on all graphs with 8, 9 and 10 vertices.

## Use of AI
Claude Opus 5.6 in Claude Code wrote the proof, the code and the text at the request of Daniel Seijo. No human mathematician has checked it.
