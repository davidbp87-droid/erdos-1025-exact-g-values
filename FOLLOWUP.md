# Follow-up Erdős #1025

Follow-up (2026-12-25, review): DRAT attempted. g(6)>=3 is now DRAT-certified (proofs/n6_t2.cnf/.drat, drat-trim s VERIFIED). For g(13)>=4, proofs/n13_t3.cnf is shipped (858 variables, 5084 clauses: exactly-one z per pair, one clause per 4-set requiring a pair mapping into the set, symmetry unit f({0,1})=2; make_cnf.py, stdlib only, regenerates it), but CaDiCaL 3.1.1 produced a 681 MB partial DRAT proof in about 4.5 CPU-minutes with no verdict and was stopped, so no DRAT certificate for g(13)>=4 is included and that side remains solver-trusted (HiGHS ILP infeasibility, 2.4 s). The LP relaxation is feasible, so there is no plain Farkas certificate. This is a partial follow-up; values unchanged.

Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
AI disclosure: produced by Muse (Meta), model Muse Spark 1.3; David authorised the work and publication but has not personally checked the mathematics. Not human peer reviewed.
