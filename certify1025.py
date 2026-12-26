#!/usr/bin/env python3
"""Generate a branch-and-bound + Farkas certificate for g(13)>=4.

Model (same encoding as make_cnf.py / pilot1025sym.py): binary
v_{x,y,z} for unordered pairs {x,y} on 13 points, z not in {x,y};
exactly one z per pair; symmetry unit v_{0,1,2}=1; one hitting
constraint per 4-set X (some pair in X maps into X).  Infeasibility
of this system is exactly: every set mapping on 13 points has an
independent 4-set, i.e. g(13)>=4.

Certificate: a branch-and-bound tree over single variables.  At each
internal node the LP relaxation is feasible and we branch on a
fractional variable (most fractional, deterministic tie-break).
At each leaf the LP relaxation is infeasible and we record a Farkas
certificate: nonnegative multipliers for the hitting constraints and
bound constraints and free multipliers for the equality constraints,
normalised so the Farkas right-hand side is -1.  check1025.py
replays the tree and verifies every leaf Farkas certificate in exact
rational arithmetic (with a residual bound, so floating-point
multipliers are checked rigorously).  No solver is trusted by the
checker; HiGHS (via SciPy) is used here only to search.

Usage: python3 certify1025.py [cert1025_g13.json.gz] [--max-nodes N]
"""
import gzip, itertools, json, sys, time
import numpy as np
from scipy.optimize import linprog
from scipy import sparse

N, T = 13, 4

def build():
    pairs = list(itertools.combinations(range(N), 2))
    var = {}
    for (x, y) in pairs:
        for z in range(N):
            if z != x and z != y:
                var[(x, y, z)] = len(var)
    eq, hit = [], []
    for (x, y) in pairs:
        eq.append([var[(x, y, z)] for z in range(N) if z != x and z != y])
    eq.append([var[(0, 1, 2)]])
    for X in itertools.combinations(range(N), T):
        hit.append([var[(x, y, z)] for x, y in itertools.combinations(X, 2)
                    for z in X if z != x and z != y])
    def mat(rows):
        d, r, c = [], [], []
        for i, idx in enumerate(rows):
            for j in idx:
                d.append(1.0); r.append(i); c.append(j)
        return sparse.csr_matrix((d, (r, c)), shape=(len(rows), len(var)))
    return var, mat(eq), mat(hit)

VAR, AEQ, AHIT = build()
NV, NE, NH = len(VAR), AEQ.shape[0], AHIT.shape[0]
# Farkas system matrix (without normalisation row, which depends on bounds):
# multipliers m = (ypos[NE], yneg[NE], z[NH], p[NV], q[NV]) >= 0 with
# AEQ^T(ypos-yneg) - AHIT^T z + p - q = 0 and
# sum(ypos-yneg) - sum(z) + u.p - l.q = -1  for leaf bounds l<=x<=u.
FARKAS_M = sparse.hstack(
    [AEQ.T, -AEQ.T, -AHIT.T, sparse.eye(NV), -sparse.eye(NV)], format="csr")
NM = FARKAS_M.shape[1]

def farkas_leaf(bounds):
    l = np.array([b[0] for b in bounds], float)
    u = np.array([b[1] for b in bounds], float)
    norm = np.concatenate([np.ones(NE), -np.ones(NE), -np.ones(NH), u, -l])
    M = sparse.vstack([FARKAS_M, sparse.csr_matrix(norm)], format="csr")
    rhs = np.concatenate([np.zeros(NV), [-1.0]])
    res = linprog(c=np.ones(NM), A_eq=M, b_eq=rhs,
                  bounds=[(0, None)] * NM, method="highs-ipm")
    assert res.status == 0, f"Farkas LP failed: {res.status} {res.message}"
    m = np.where(res.x > 1e-9, res.x, 0.0)
    # verify margin condition exactly as the checker will (float preview)
    r = FARKAS_M.dot(m)
    S = float(norm.dot(m))
    margin = -S - float(np.sum(np.abs(r) * u))
    assert margin > 0.5, f"Farkas margin too small: {margin}"
    supp = [[int(i), float(m[i])] for i in range(NM) if m[i] > 0]
    return supp, margin

def main():
    out = "cert1025_g13.json.gz"
    max_nodes = None
    args = sys.argv[1:]
    for i, a in enumerate(args):
        if a == "--max-nodes":
            max_nodes = int(args[i + 1])
        elif not a.startswith("--"):
            out = a
    nodes = leaves = 0
    t0 = time.time()
    sys.setrecursionlimit(10000)

    def dfs(bounds, depth):
        nonlocal nodes, leaves
        nodes += 1
        if nodes % 50 == 0:
            print(f"nodes {nodes} leaves {leaves} depth {depth} "
                  f"time {time.time()-t0:.1f}s", flush=True)
        if max_nodes is not None and nodes > max_nodes:
            raise RuntimeError("max-nodes exceeded")
        res = linprog(c=np.zeros(NV), A_ub=-AHIT, b_ub=-np.ones(NH),
                      A_eq=AEQ, b_eq=np.ones(NE), bounds=bounds, method="highs")
        if res.status == 2:
            leaves += 1
            supp, margin = farkas_leaf(bounds)
            return {"leaf": supp, "margin": margin}
        assert res.status == 0, f"LP status {res.status}: {res.message}"
        x = res.x
        frac = [j for j in range(NV) if 1e-6 < x[j] < 1 - 1e-6]
        assert frac, "integer solution found: g(13)>=4 would be false"
        j = max(frac, key=lambda j: (min(x[j], 1 - x[j]), -j))
        children = []
        for val in (1, 0):
            b = list(bounds); b[j] = (val, val)
            children.append(dfs(b, depth + 1))
        return {"branch": int(j), "children": children}  # child 0: x_j=1, child 1: x_j=0

    tree = dfs([(0, 1)] * NV, 0)
    cert = {"n": N, "t": T, "nvars": NV, "neq": NE, "nhit": NH,
            "nodes": nodes, "leaves": leaves, "tree": tree}
    with gzip.open(out, "wt") as f:
        json.dump(cert, f)
    print(f"CERTIFICATE WRITTEN {out} nodes={nodes} leaves={leaves} "
          f"time={time.time()-t0:.1f}s")

if __name__ == "__main__":
    main()
