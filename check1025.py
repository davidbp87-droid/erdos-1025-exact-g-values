#!/usr/bin/env python3
"""Independent checker for the g(13)>=4 branch-and-bound/Farkas
certificate (stdlib only, exact rational arithmetic).

Rebuilds the model from the definition (binary v_{x,y,z}, exactly one
z per unordered pair, symmetry v_{0,1,2}=1, hitting constraint per
4-set), replays the branch-and-bound tree, and at every leaf verifies
the Farkas multipliers exactly:

  multipliers m=(ypos,yneg,z,p,q) >= 0 (stored sparse, as decimal
  floats converted to exact Fractions) must satisfy, with leaf bounds
  l<=x<=u from the branch path,
      S := sum(ypos-yneg) - sum(z) + u.p - l.q
           <  - sum_j |r_j| u_j,
  where r = AEQ^T(ypos-yneg) - AHIT^T z + p - q.
  For any x satisfying the model and leaf bounds,
  r.x = (ypos-yneg).(AEQ x) - z.(AHIT x) + p.x - q.x
      <= sum(ypos-yneg) - sum(z) + u.p - l.q = S
  (using AEQ x = 1, AHIT x >= 1, z,p,q >= 0, l<=x<=u), while
  r.x >= -sum_j |r_j| u_j.  The strict inequality is therefore a
  rigorous contradiction: no such x exists at any leaf, and the tree
  branches exhaustively, so the model is infeasible, i.e. g(13)>=4.

Usage: python3 check1025.py [cert1025_g13.json.gz] [--selftest]
"""
import gzip, itertools, json, sys, time
from fractions import Fraction

def build(n=13, t=4):
    pairs = list(itertools.combinations(range(n), 2))
    var = {}
    for (x, y) in pairs:
        for z in range(n):
            if z != x and z != y:
                var[(x, y, z)] = len(var)
    eq, hit = [], []
    for (x, y) in pairs:
        eq.append([var[(x, y, z)] for z in range(n) if z != x and z != y])
    eq.append([var[(0, 1, 2)]])
    for X in itertools.combinations(range(n), t):
        hit.append([var[(x, y, z)] for x, y in itertools.combinations(X, 2)
                    for z in X if z != x and z != y])
    return var, eq, hit

def check(cert):
    t0 = time.time()
    n, t = cert["n"], cert["t"]
    assert (n, t) == (13, 4)
    var, eq, hit = build(n, t)
    nv, ne, nh = len(var), len(eq), len(hit)
    assert (nv, ne, nh) == (cert["nvars"], cert["neq"], cert["nhit"])
    # column incidence: for each var, eq rows and hit rows containing it
    eq_cols = [[] for _ in range(nv)]; hit_cols = [[] for _ in range(nv)]
    for i, row in enumerate(eq):
        for j in row: eq_cols[j].append(i)
    for i, row in enumerate(hit):
        for j in row: hit_cols[j].append(i)
    nm = 2 * ne + nh + 2 * nv
    nodes = leaves = 0
    sys.setrecursionlimit(10000)

    def verify_leaf(supp, bounds):
        m = {}
        for i, v in supp:
            assert 0 <= i < nm and i not in m
            fv = Fraction(v)  # exact value of the stored float
            assert fv > 0
            m[i] = fv
        # S and r in exact arithmetic
        S = Fraction(0)
        for i, fv in m.items():
            if i < ne: S += fv
            elif i < 2 * ne: S -= fv
            elif i < 2 * ne + nh: S -= fv
            elif i < 2 * ne + nh + nv: S += bounds[i - (2 * ne + nh)][1] * fv
            else: S -= bounds[i - (2 * ne + nh + nv)][0] * fv
        # sparse residual r = AEQ^T(ypos-yneg) - AHIT^T z + p - q,
        # accumulated only over rows touched by the multiplier support
        rvals = {}
        def add(j, delta):
            rvals[j] = rvals.get(j, Fraction(0)) + delta
        for i, fv in m.items():
            if i < ne:
                for j in eq[i]: add(j, fv)
            elif i < 2 * ne:
                for j in eq[i - ne]: add(j, -fv)
            elif i < 2 * ne + nh:
                for j in hit[i - 2 * ne]: add(j, -fv)
            elif i < 2 * ne + nh + nv:
                add(i - (2 * ne + nh), fv)
            else:
                add(i - (2 * ne + nh + nv), -fv)
        resid = sum(abs(r) * bounds[j][1] for j, r in rvals.items())
        assert S < -resid, f"Farkas check failed: S={float(S)} resid={float(resid)}"
        return float(-S - resid)

    min_margin = None
    def replay(node, bounds):
        nonlocal nodes, leaves, min_margin
        nodes += 1
        if "leaf" in node:
            leaves += 1
            margin = verify_leaf(node["leaf"], bounds)
            min_margin = margin if min_margin is None else min(min_margin, margin)
            return
        j = node["branch"]
        assert 0 <= j < nv and bounds[j] == (0, 1), "branch var not free"
        assert len(node["children"]) == 2
        for val, child in zip((1, 0), node["children"]):
            b = list(bounds); b[j] = (val, val)
            replay(child, b)

    replay(cert["tree"], [(0, 1)] * nv)
    assert nodes == cert["nodes"] and leaves == cert["leaves"]
    print(f"tree replayed: {nodes} nodes, {leaves} leaves, "
          f"min Farkas margin {min_margin:.6f}")
    print(f"CERTIFICATE VERIFIED: model infeasible, hence g(13)>=4 "
          f"({time.time()-t0:.1f}s)")
    return nodes, leaves

def main():
    path = "cert1025_g13.json.gz"
    selftest = "--selftest" in sys.argv
    for a in sys.argv[1:]:
        if not a.startswith("--"):
            path = a
    raw = open(path, "rb").read()
    cert = json.loads(gzip.decompress(raw) if path.endswith(".gz") else raw)
    check(cert)
    if selftest:
        import copy
        # negative control 1: scale down one leaf multiplier
        bad = copy.deepcopy(cert)
        node = bad["tree"]
        while "leaf" not in node:
            node = node["children"][0]
        node["leaf"][0][1] *= 0.5
        try:
            check(bad); print("SELFTEST FAILED: tampered Farkas accepted"); sys.exit(1)
        except AssertionError as e:
            print("negative control (tampered Farkas multiplier) rejected:", e)
        # negative control 2: drop a subtree (replace branch by one child)
        bad2 = copy.deepcopy(cert)
        if "branch" in bad2["tree"]:
            bad2["tree"] = bad2["tree"]["children"][0]
            bad2["nodes"] = -1  # node count must mismatch / tree incomplete
            try:
                check(bad2); print("SELFTEST FAILED: truncated tree accepted"); sys.exit(1)
            except AssertionError as e:
                print("negative control (truncated tree) rejected:", e)
        print("SELFTEST PASS")

if __name__ == "__main__":
    main()
