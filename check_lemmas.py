"""Tests of the single steps of PROOF.md on concrete graphs.  Vertex sets are bit masks.  No assert; exit code 1 on failure.
Centres are computed here by a direct search for a cycle through three given vertices (not by the method of centres.cpp)."""
import random, sys
from itertools import combinations

def bits(S):
    while S:
        b = S & -S; yield b.bit_length() - 1; S ^= b
def pc(S): return bin(S).count("1")

def cycle_through(a, allowed, three):
    """is there a cycle inside `allowed` that contains the three vertices of the mask `three`?"""
    s = (three & -three).bit_length() - 1
    seen = set()
    stack = [(s, 1 << s)]
    while stack:
        x, P = stack.pop()
        if P & three == three and pc(P) >= 3 and a[x] >> s & 1: return True
        for y in bits(a[x] & allowed & ~P):
            t = (y, P | 1 << y)
            if t not in seen: seen.add(t); stack.append(t)
    return False

def is_centre(a, V, v):
    N = list(bits(a[v] & V))
    return any(cycle_through(a, V & ~(1 << v), sum(1 << x for x in t)) for t in combinations(N, 3))
def centres(a, V): return sum(1 << v for v in bits(V) if is_centre(a, V, v))

def comp(a, V, x):
    C = 1 << x; F = C
    while F:
        G = 0
        for y in bits(F): G |= a[y]
        F = G & V & ~C; C |= F
    return C
def connected(a, V): return V == 0 or comp(a, V, (V & -V).bit_length() - 1) == V
def nb(a, X):
    G = 0
    for y in bits(X): G |= a[y]
    return G & ~X
def three_connected(a, V):
    vs = list(bits(V))
    if len(vs) < 4: return False
    return all(connected(a, V & ~sum(1 << x for x in S)) for k in range(3) for S in combinations(vs, k))
def edges(a, V): return sum(pc(a[x] & V) for x in bits(V)) // 2
def path_through(a, V, y1, y, y2):
    """path in V from y1 to y2 through y"""
    b = list(a) + [0]; z = len(a)                      # new vertex z adjacent to y1 and y2: cycle through z, y1, y, y2
    b[z] = 1 << y1 | 1 << y2; b[y1] |= 1 << z; b[y2] |= 1 << z
    # a cycle through z and y uses the edges z-y1 and z-y2
    s = 1 << z | 1 << y | 1 << y1
    return cycle_through(b, V | 1 << z, s)

def with_edges(a, E, extra=0):
    b = list(a) + [0] * extra
    for x, y in E: b[x] |= 1 << y; b[y] |= 1 << x
    return b

fail = []; stat = {}
def count(k, n=1): stat[k] = stat.get(k, 0) + n
def need(c, what, a):
    if not c: fail.append((what, a))

def local(a, n, v, T):
    """Lemmas 4, 5, 6 and the count of Section 7 for a 3-connected graph with a vertex v of degree 3 that is not a centre"""
    V = (1 << n) - 1; H = V & ~(1 << v); A = list(bits(a[v])); K = []
    h = [x & ~(1 << v) for x in a]; h[v] = 0
    for i in range(3):
        ai = A[i]; oth = [A[j] for j in range(3) if j != i]; om = 1 << oth[0] | 1 << oth[1]
        fam = []
        free = [x for x in bits(H & ~om & ~(1 << ai))]
        for m in range(1 << len(free)):
            X = 1 << ai
            for k, x in enumerate(free):
                if m >> k & 1: X |= 1 << x
            if pc(nb(h, X)) == 2 and connected(h, X): fam.append(X)
        need(fam, "family empty", a)
        if not fam: return
        L = min(fam, key=pc); need(all(L & X == L for X in fam), "no least set", a); K.append(L)
        need(not any(cycle_through(h, H, om | 1 << x) for x in bits(L)), "least set meets a cycle", a)
    need(K[0] & K[1] == 0 and K[0] & K[2] == 0 and K[1] & K[2] == 0, "least sets not disjoint", a)
    count("vertices of degree 3 that are not centres")
    for i in range(3):
        X = K[i]; u, w = list(bits(nb(h, X))); out = V & ~X; ai = A[i]
        need(a[v] & X == 1 << ai, "v has another neighbour in K", a)
        two = {y: pc(a[y] & out) >= 2 for y in (u, v, w)}
        need(two[v], "v outside", a)
        for y, y1, y2 in ((v, u, w), (u, v, w), (w, u, v)):
            if two[y]: need(path_through(a, out, y1, y, y2), "no path through y", a); count("paths")
        S = 1 << u | 1 << w
        P = with_edges([x if (X | S) >> k & 1 else 0 for k, x in enumerate(a)], [(u, w)])
        P = [x & (X | S) for x in P]
        need(centres(P, X | S) & X & ~T == 0, "Lemma 6(a)", a)
        rho = edges(a, V) - edges(a, out)
        need(rho == edges(P, X | S), "rho", a)
        need(edges(a, V) == rho + 2 + edges(a, out & ~(1 << v)), "count", a)
        M = with_edges(P, [(v, ai), (v, u), (v, w)]); CM = centres(M, X | S | 1 << v) & X
        if pc(X) >= 2 and two[u] and two[w]:
            count("sets K with at least two vertices"); need(CM & ~T == 0, "Lemma 6(b)", a)
        elif pc(X) == 1 and CM & ~T: count("control: the argument of Lemma 6(b) fails for one vertex")

def fragments(a, n, T):
    """Lemma 2, steps (i)-(iii): fragments L (3 neighbours, something left outside) with a vertex w not in T among their neighbours"""
    V = (1 << n) - 1; marked = []
    for L in range(1, V):
        N = nb(a, L)
        if pc(N) == 3 and V & ~(L | N) and N & ~T: marked.append(L)
    for w in bits(V & ~T): need(any(nb(a, L) >> w & 1 for L in marked), "vertex in no cut", a)
    for L in marked:
        if pc(L) == 2:
            s, t = bits(L); N = nb(a, L)
            need(not (a[s] >> t & 1 and a[s] & N == N and a[t] & N == N), "two twins", a)
    if any(pc(L) <= 2 for L in marked): count("control: small marked fragments exist"); return
    mins = [L for L in marked if not any(M != L and M & L == M for M in marked)]
    need(all(L & ~T == 0 for L in mins), "minimal marked fragment", a)
    need(pc(T) >= 6, "six centres", a); count("graphs without small marked fragments")

def glued(rnd):
    """{w,x,y} and three connected parts of three vertices, random edges"""
    n = 12; a = [0] * n
    def e(p, q): a[p] |= 1 << q; a[q] |= 1 << p
    for i in range(3):
        Q = [3 + 3 * i + j for j in range(3)]
        for p, q in combinations(Q, 2):
            if rnd.random() < .9: e(p, q)
        e(0, rnd.choice(Q))
        for s in (1, 2):
            for p in Q:
                if rnd.random() < .7: e(s, p)
    if rnd.random() < .3: e(1, 2)
    return n, a

def g6(s):
    n = ord(s[0]) - 63; a = [0] * n; k = 0
    for j in range(1, n):
        for i in range(j):
            if (ord(s[1 + k // 6]) - 63) >> (5 - k % 6) & 1: a[i] |= 1 << j; a[j] |= 1 << i
            k += 1
    return n, a

def main():
    rnd = random.Random(916)
    # control of the centre test
    K4 = g6("C~")[1]; need(centres(K4, 15) == 15, "K4", K4)
    K33 = [56, 56, 56, 7, 7, 7]; need(centres(K33, 63) == 0, "K33", K33)
    # arithmetic of Sections 4, 5 and 7
    c = lambda h: 0 if h <= 3 else (h - 2) * (h - 3) // 2
    for h in range(5, 80):
        need(all(c(i + 2) + c(h - i) <= c(h) - (h - 3) for i in range(1, h - 2)), "Section 7 numbers", h)
        need(h // 2 <= h - 3, "half", h)
        need(6 - (h - 2) * (h - 3) + h * (h - 5) == 0, "Section 5 numbers", h)
        for i in range(2, h - 1):
            for j in range(2, h - i + 1):
                need(c(i + 2) + c(j + 2) == c(i + j) + 1 - (i - 2) * (j - 2), "Section 4 numbers", (i, j))
                need(i + j != h or c(i) + c(j) < c(h), "Section 4 numbers, xy an edge", (i, j))
    need(c(6 + 2) + c(2) > c(8) - 5, "control numbers", 8)          # i = h-2 is really excluded in Section 7 (h = 8, i = 6)
    # random sparse graphs
    want = {6: 60, 7: 400, 8: 700, 9: 500, 10: 200}
    for n, k in want.items():
        got = tries = 0
        while got < k and tries < 400000:
            tries += 1
            m = rnd.randint(max(2 * n - 5, (3 * n + 1) // 2), 2 * n); a = [0] * n
            prs = rnd.sample([(i, j) for i in range(n) for j in range(i)], m)
            for x, y in prs: a[x] |= 1 << y; a[y] |= 1 << x
            if min(map(pc, a)) < 3 or not three_connected(a, (1 << n) - 1): continue
            D = [v for v in range(n) if pc(a[v]) == 3 and not is_centre(a, (1 << n) - 1, v)]
            if not D: continue
            got += 1; T = centres(a, (1 << n) - 1); count("graphs, n = %d" % n)
            for v in D: local(a, n, v, T)
        need(got == k, "too few graphs", n)
    for s in open("reg4.g6"):
        n, a = g6(s.strip()); V = (1 << n) - 1
        need(all(pc(x) == 4 for x in a), "not 4-regular", a)
        count("4-regular graphs read")
        if not three_connected(a, V): continue
        T = centres(a, V)
        if T != V: count("3-connected 4-regular graphs with a vertex that is not a centre"); fragments(a, n, T)
    k = 0
    while k < 150:
        n, a = glued(rnd); V = (1 << n) - 1
        if min(map(pc, a)) < 3 or not three_connected(a, V): continue
        T = centres(a, V)
        if T != V: k += 1; count("glued graphs"); fragments(a, n, T)
    for k in stat: print("%8d  %s" % (stat[k], k))
    for k in ("control: the argument of Lemma 6(b) fails for one vertex", "sets K with at least two vertices", "graphs without small marked fragments", "control: small marked fragments exist"):
        need(stat.get(k, 0) > 0, "never tested: " + k, 0)
    for f in fail[:10]: print("FAILED", f)
    print("OK" if not fail else "%d FAILURES" % len(fail)); return 1 if fail else 0
sys.exit(main())
