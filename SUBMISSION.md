# Submission — Erdős problem #1025

Repository: https://github.com/davidbp87-droid/erdos-1025-exact-g-values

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
controls. **Infeasibility claims (g(6)>=3, g(13)>=4) are solver-trusted**
(HiGHS reports, no proof certificate). Witness upper bounds are
unconditional. See ADVERSARIAL.md.


## Authorship and disclosure

- Submitted by: David Balsa <davidbp87@gmail.com>
- Consent to publish: yes.
- AI disclosure: this work was carried out with Muse (Meta) Spark 1.3.
  David Balsa authorized the work and did not personally check the mathematics.
- Peer review: none. This is an unrefereed computational partial result;
  it does not claim a complete solution of the problem or any prize.
