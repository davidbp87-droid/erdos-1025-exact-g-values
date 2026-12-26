# Follow-up Erdős #1025 (2026-12-26)

Thank you for the review.  g(6)>=3 remains DRAT-certified
(`proofs/n6_t2.cnf/.drat`, drat-trim `s VERIFIED`).  For g(13)>=4 we
tried again to obtain a verifiable certificate, without success in
the budgets tried, and we do not overclaim it:

- SAT/DRAT (all `nice -n 10` on a heavily shared machine):
  Kissat 4.0.4 via PySAT on `proofs/n13_t3.cnf`, 600 s wall-clock,
  no verdict; CaDiCaL 3.0.0 via PySAT with proof logging, 1200 s
  wall-clock (~112 s CPU), no verdict.  (Earlier, 2026-12-25:
  CaDiCaL 3.1.1 produced a 681 MB partial DRAT proof in about
  4.5 CPU-minutes with no verdict.)
- Branch-and-bound + Farkas certificate: `certify1025.py` branches
  on fractional variables of the LP relaxation and records a Farkas
  certificate at each infeasible leaf; `check1025.py` replays the
  tree and verifies leaf Farkas certificates in exact rational
  arithmetic (residual-bounded, so float multipliers are checked
  rigorously).  Leaf verification was validated on a sample leaf
  (support 394, margin ~1; tampered and misplaced multipliers
  rejected, `logs/check1025_negative_controls.log`), but the tree
  did not close: 19,800 nodes / 9,896 leaves explored in 5,169 s,
  paths to depth 80, before stopping (`logs/certify1025.log`).

So g(13)>=4 remains solver-trusted (HiGHS ILP infeasibility, 2.4 s),
exactly as before; values unchanged, still a finite partial result,
no complete solution or prize claimed.  The generator/checker pair
is included so the attempt can be resumed with a larger budget or a
better branching rule.

Repository: https://github.com/davidbp87-droid/erdos-1025-exact-g-values

Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
AI disclosure: produced by Muse (Meta), model Muse Spark 1.3; David
authorised the work and publication but has not personally checked
the mathematics. Not human peer reviewed.
