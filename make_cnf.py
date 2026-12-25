#!/usr/bin/env python3
"""Generate DIMACS CNFs for the infeasibility sides of Erdős #1025
(added 2026-12-25 for DRAT certificates): (n,t)=(6,2) gives g(6)>=3
and (13,3) gives g(13)>=4, i.e. every set mapping f on n points has an
independent (t+1)-set.  Encoding: variable v_{x,y,z} for unordered
pair {x,y} and z not in {x,y} (f({x,y})=z), exactly one z per pair;
one clause per (t+1)-set X requiring some pair in X to map into X
(X not independent).  For n=13 one symmetry-breaking unit
v_{0,1,2} (relabel points so f({0,1})=2); n=6 has none.  Stdlib only.
Check:
  python3 make_cnf.py
  cadical proofs/n13_t3.cnf proofs/n13_t3.drat
  drat-trim proofs/n13_t3.cnf proofs/n13_t3.drat"""
import itertools, os
HERE=os.path.dirname(os.path.abspath(__file__))
def gen(n,t,sym,path):
    vid={}; nxt=1
    for x,y in itertools.combinations(range(n),2):
        for z in range(n):
            if z not in (x,y): vid[x,y,z]=nxt; nxt+=1
    clauses=[[vid[0,1,2]]] if sym else []
    for x,y in itertools.combinations(range(n),2):
        vs=[vid[x,y,z] for z in range(n) if z not in (x,y)]
        clauses.append(vs)
        for a,b in itertools.combinations(vs,2): clauses.append([-a,-b])
    for X in itertools.combinations(range(n),t+1):
        clauses.append([vid[x,y,z] for x,y in itertools.combinations(X,2)
                        for z in X if z not in (x,y)])
    with open(path,"w") as f:
        f.write(f"p cnf {nxt-1} {len(clauses)}\n")
        for c in clauses: f.write(" ".join(map(str,c))+" 0\n")
    print(path,"vars",nxt-1,"clauses",len(clauses))
def main():
    out=os.path.join(HERE,"proofs"); os.makedirs(out,exist_ok=True)
    gen(6,2,False,os.path.join(out,"n6_t2.cnf"))
    gen(13,3,True,os.path.join(out,"n13_t3.cnf"))
if __name__=="__main__": main()
