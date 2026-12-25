#!/usr/bin/env python3
"""Stdlib verifier, unordered-pair (Sym2) convention of Formal Conjectures:
f({x,y}) not in {x,y}; X independent iff f({x,y}) not in X for all x!=y in X.
Checks witnesses have no independent t-set."""
import itertools, json, sys

def check(n, t, f):
    pairs = list(itertools.combinations(range(n), 2))
    assert set(f.keys()) == {f"{x},{y}" for x, y in pairs}
    for (x, y) in pairs:
        z = f[f"{x},{y}"]
        assert 0 <= z < n and z != x and z != y, (x, y, z)
    for X in itertools.combinations(range(n), t):
        assert any(f[f"{x},{y}"] in X for x, y in itertools.combinations(X, 2)), \
            f"independent {t}-set {X}"
    return True

def main():
    data = json.load(open("witnesses.json"))
    for name, w in sorted(data.items()):
        check(w["n"], w["t"], w["f"])
        print(name, "OK: no independent", w["t"], "set")
    w = data["n5_no_indep3"]
    bad = dict(w["f"]); bad["0,1"] = 0
    for name, (n, t, f) in {
        "f(x,y)=x": (5, 3, bad),
        "missing pair": (5, 3, {k: v for k, v in w["f"].items() if k != "0,1"}),
        "claimed t=2": (5, 2, w["f"]),
    }.items():
        try:
            check(n, t, f)
        except AssertionError:
            print(f"negative control {name}: rejected")
        else:
            print(f"negative control {name}: NOT REJECTED"); sys.exit(1)
    print("ALL CHECKS PASS")

if __name__ == "__main__":
    main()
