# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Repair: serpentine-specific mechanisms vs thick-equivalent. See PREREG_REPAIR.md."""
import numpy as np, hashlib, json, os
from serpentine_glue import CELLS,INDEX,X,PHI,BETA,EI,EJ,EDX,DEG,N,L,K_GLUE,K_LAY,DT,T,gate_delta,run
# 2-step detour edges same direction
D2=[]
for i,(q,r) in enumerate(CELLS):
    for dq,dr in [(1,0),(1,-1),(0,-1),(-1,0),(-1,1),(0,1)]:
        j=INDEX.get((q+2*dq,r+2*dr))
        if j is not None: D2.append((i,j,X[j]-X[i]))
D2I=np.array([e[0] for e in D2]); D2J=np.array([e[1] for e in D2]); D2X=np.array([e[2] for e in D2])
D2DEG=np.maximum(np.bincount(D2I,minlength=N).astype(float),1)
S=np.array([1.,-1,1])
def run_mech(seeds,mech):
    if mech=="thick": return run(seeds,thickness=1.5)
    if mech=="straight": return run(seeds)
    if mech=="elastic_neg": return run(seeds,path=1.5,elastic=-0.5)
    Sn=len(seeds); omega=np.empty((Sn,L,N)); theta=np.empty((Sn,L,N))
    for k,seed in enumerate(seeds):
        rng=np.random.default_rng(seed)
        omega[k]=rng.normal(0,0.25,size=(L,N)); theta[k]=rng.uniform(-np.pi,np.pi,size=(L,N))
    base=1.33*BETA*1.5*EDX
    alpha=S[:,None]*base[None,:]
    if mech=="alt_bend":
        alpha=alpha+S[:,None]*(0.15*np.where(np.arange(len(EI))%2,1,-1))[None,:]
    alpha2=S[:,None]*(1.33*BETA*1.5*D2X)[None,:]
    for _ in range(int(T/DT)):
        diff=theta[:,:,EJ]-theta[:,:,EI]-alpha[None]
        if mech=="distributed":
            contrib=np.mean([np.sin(theta[:,:,EJ]-theta[:,:,EI]-alpha[None]*sc) for sc in (0.8,1.0,1.2)],axis=0)
        else: contrib=np.sin(diff)
        glue=np.zeros_like(theta)
        for l in range(L): np.add.at(glue[:,l].T,EI,contrib[:,l].T)
        glue=(K_GLUE/DEG[None,None,:])*glue
        if mech=="detour2":
            c2=np.sin(theta[:,:,D2J]-theta[:,:,D2I]-alpha2[None])
            g2=np.zeros_like(theta)
            for l in range(L): np.add.at(g2[:,l].T,D2I,c2[:,l].T)
            glue=0.5*glue+0.5*(K_GLUE/D2DEG[None,None,:])*g2
        d=omega+glue
        for l in range(L):
            neigh=[p for p in (l-1,l+1) if 0<=p<L]
            for p in neigh: d[:,l]+=(K_LAY/len(neigh))*(S[l]*S[p])*np.sin(theta[:,p]-theta[:,l])
        d+=0.30*np.sin(S[None,:,None]*PHI[None,None,:]-theta)
        theta=theta+DT*d
    fid=np.abs(np.mean(np.exp(1j*(theta-S[None,:,None]*PHI[None,None,:])),axis=2)).mean(1)
    return {"fidelity":float(fid.mean())}
if __name__=="__main__":
    here=os.path.dirname(os.path.abspath(__file__))
    print("repair prereg sha256",hashlib.sha256(open(here+"/PREREG_REPAIR.md","rb").read()).hexdigest()[:12])
    out={}
    for name,seeds in [("C",list(range(4300,4332))),("D",list(range(4400,4432)))]:
        res={m:run_mech(seeds,m) for m in ["straight","thick","alt_bend","distributed","elastic_neg","detour2"]}
        f={k:v["fidelity"] for k,v in res.items()}
        c={"R1_alt_bend":f["alt_bend"]>=f["thick"]+0.02,"R2_distributed":f["distributed"]>=f["thick"]+0.02,
           "R3_elastic_neg":f["elastic_neg"]>=f["thick"]+0.02,"R4_detour2":f["detour2"]>=f["thick"]+0.02,
           "R5_best_beats_straight":max(f[m] for m in ["alt_bend","distributed","elastic_neg","detour2"])>=f["straight"]+0.03,
           "R6_gate_zero":gate_delta()==0}
        out[name]={"arms":res,"claims":c}
        print(name,f"{sum(c.values())}/6",{k:round(v,3) for k,v in f.items()},"breaks",[k for k,v in c.items() if not v])
    json.dump(out,open(here+"/RESULTS_REPAIR.json","w"),indent=2)
