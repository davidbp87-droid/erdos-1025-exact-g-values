# Adversarial checks — #1025

- Convention check: Formal Conjectures formalizes f on Sym2 (unordered pairs,
  x!=y). An earlier ordered-pair/diagonal formulation was discarded for
  lower-bound claims because it is a different (stronger) condition; all
  results here use the unordered convention.
- Witnesses verified by enumeration of all t-sets.
- Negative controls (all rejected): f({x,y})=x, missing pair, false claim
  of no independent 2-set.
- Symmetry break f({0,1})=2 is valid by relabelling (fix 0,1, send
  f({0,1}) to 2).
- Solver-trusted caveat: infeasibility (g(6)>=3, g(13)>=4 and the larger
  n t=4 cases) rests on HiGHS without a proof certificate. Upper bounds
  g(5)<=2, g(9)<=3 are unconditional from witnesses.
- Monotonicity: g nondecreasing by restriction to a subset; used only as
  stated.
