# Erdős #1025 — finite computational result

Exact small values of g(n) in Erdős problem #1025 (set mappings):
f maps unordered pairs {x,y} to an element outside {x,y}; X is independent
if f({x,y}) not in X for all x!=y in X; g(n) is the guaranteed independent
set size. The order g(n) ~ n^{1/2} is known (Spencer; Conlon-Fox-Sudakov);
exact finite values are the subject here. Convention follows Formal
Conjectures (Sym2, x!=y). No table of exact small values was found in
searches on 2026-12-24.

## Result

- g(5)=2: explicit f on 5 points with no independent triple
  (witnesses.json), and g(5)>=2 trivially / g(4)<=2 similarly.
- g(6)=3, and in fact **g(n)=3 for 6<=n<=9**: every f on 6 points has an
  independent triple (ILP infeasibility of a counterexample), g is
  nondecreasing, and an explicit f on 9 points has no independent 4-set.
- g(13)>=4 (counterexample ILP infeasible for n=13,14,15,16,17,18,20,24,
  t=4), so the threshold for independent 4-sets is at most 13; whether
  f on 10, 11 or 12 points without independent 4-set exists was not decided
  (ILP timeouts).

## Method

ILP decision form (pilot1025sym.py, SciPy/HiGHS): binary variables
v_{x,y,z} for unordered pairs, exactly one z per pair, hitting constraint
for every t-set; symmetry break f({0,1})=2.

## Verification and caveat

`python3 verify.py` (stdlib) verifies witnesses directly, plus negative
controls. DRAT status (2026-12-25): g(6)>=3 now has a DRAT certificate
(`proofs/n6_t2.cnf/.drat`, drat-trim `s VERIFIED`). For g(13)>=4 the
CNF is shipped (`proofs/n13_t3.cnf`, 858 variables, 5084 clauses,
symmetry unit f({0,1})=2; `make_cnf.py` regenerates both), but a DRAT
proof was **not** obtained in the timebox: CaDiCaL 3.1.1 ran about
4.5 CPU-minutes producing a 681 MB partial proof with no verdict, and
was stopped. So g(13)>=4 remains solver-trusted (HiGHS ILP, 2.4 s in
`sym1025b.log`); the LP relaxation of the encoding is feasible, so no
simple Farkas certificate exists for it. Witness upper bounds are
unconditional. See ADVERSARIAL.md.
