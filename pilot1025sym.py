import itertools,time,sys,json
import numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy import sparse

def decide(n,t,tl=300,seed=1):
    rng=np.random.default_rng(seed)
    pairs=list(itertools.combinations(range(n),2))
    var={}
    for (x,y) in pairs:
        for z in range(n):
            if z!=x and z!=y: var[(x,y,z)]=len(var)
    rows=[]
    for (x,y) in pairs:
        rows.append(([var[(x,y,z)] for z in range(n) if z!=x and z!=y],1,1))
    rows.append(([var[(0,1,2)]],1,1))  # symmetry f({0,1})=2
    for X in itertools.combinations(range(n),t):
        rows.append(([var[(x,y,z)] for x,y in itertools.combinations(X,2) for z in X if z!=x and z!=y],1,np.inf))
    data=[];rr=[];cc=[];lo=[];hi=[]
    for r,(idx,l,u) in enumerate(rows):
        for j in idx:data.append(1.0);rr.append(r);cc.append(j)
        lo.append(l);hi.append(u)
    A=sparse.csr_matrix((data,(rr,cc)),shape=(len(rows),len(var)))
    obj=rng.random(len(var))
    t0=time.time()
    res=milp(obj,integrality=np.ones(len(var)),bounds=Bounds(0,1),
             constraints=LinearConstraint(A,lo,hi),options={'time_limit':tl})
    print(f"1025sym n={n} no-indep-{t} status={res.status} time={time.time()-t0:.1f} msg={res.message[:70]}",flush=True)
    if res.x is not None:
        f={}
        for (x,y,z),j in var.items():
            if res.x[j]>0.5:f[f"{x},{y}"]=z
        print("f=",json.dumps(f),flush=True)
    return res

if __name__=="__main__":
    for a in sys.argv[1:]:
        n,t,tl=map(int,a.split(":")); decide(n,t,tl=tl)
