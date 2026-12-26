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
- Solver-trusted caveat: g(6)>=3 is DRAT-certified; g(13)>=4 and the
  larger n t=4 cases rest on HiGHS without a proof certificate.
  Certificate attempts for g(13)>=4 (2026-12-25/26): CaDiCaL DRAT
  (681 MB partial proof, no verdict; again 1200 s wall 2026-12-26),
  Kissat 600 s wall no verdict, branch-and-bound + Farkas tree
  19,800 nodes / 9,896 leaves in 5,169 s not closed (depth to 80).
  Leaf Farkas verification itself was validated (margin ~1, tampered
  and misplaced multipliers rejected in exact arithmetic).  Upper
  bounds g(5)<=2, g(9)<=3 are unconditional from witnesses.
- Monotonicity: g nondecreasing by restriction to a subset; used only as
  stated.
