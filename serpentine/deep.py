# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Deep: detour routing geometry vs averaging. See PREREG_DEEP.md."""
import numpy as np, hashlib, json, os
from serpentine_glue import EI,EJ,EDX,DEG,N,L,PHI,BETA,K_GLUE,K_LAY,DT,T,gate_delta,run
from repair import D2I,D2J,D2X,D2DEG
rng=np.random.default_rng(777)
SCR_I=rng.integers(0,N,size=len(D2I)); SCR_J=rng.integers(0,N,size=len(D2I)); SCR_X=rng.permutation(D2X)
SCR_DEG=np.maximum(np.bincount(SCR_I,minlength=N).astype(float),1)
def run_detour(seeds,frac=0.5,path=1.5,scrambled=False,anchor=0.30,signs=(1,-1,1)):
    S=np.array(signs,float); Sn=len(seeds)
    omega=np.empty((Sn,L,N)); theta=np.empty((Sn,L,N))
    for k,seed in enumerate(seeds):
        r=np.random.default_rng(seed); omega[k]=r.normal(0,0.25,size=(L,N)); theta[k]=r.uniform(-np.pi,np.pi,size=(L,N))
    alpha=S[:,None]*(1.33*BETA*path*EDX)[None,:]
    ei,ej,ex,deg=(SCR_I,SCR_J,SCR_X,SCR_DEG) if scrambled else (D2I,D2J,D2X,D2DEG)
    alpha2=S[:,None]*(1.33*BETA*path*ex)[None,:]
    for _ in range(int(T/DT)):
        glue=np.zeros_like(theta); g2=np.zeros_like(theta)
        c=np.sin(theta[:,:,EJ]-theta[:,:,EI]-alpha[None])
        c2=np.sin(theta[:,:,ej]-theta[:,:,ei]-alpha2[None])
        for l in range(L):
            np.add.at(glue[:,l].T,EI,c[:,l].T); np.add.at(g2[:,l].T,ei,c2[:,l].T)
        glue=(1-frac)*(K_GLUE/DEG[None,None,:])*glue+frac*(K_GLUE/deg[None,None,:])*g2
        d=omega+glue
        for l in range(L):
            neigh=[p for p in (l-1,l+1) if 0<=p<L]
            for p in neigh: d[:,l]+=(K_LAY/len(neigh))*(S[l]*S[p])*np.sin(theta[:,p]-theta[:,l])
        d+=anchor*np.sin(S[None,:,None]*PHI[None,None,:]-theta); theta=theta+DT*d
    fid=np.abs(np.mean(np.exp(1j*(theta-S[None,:,None]*PHI[None,None,:])),axis=2)).mean(1)
    divs=[]
    for k in range(Sn):
        h,_=np.histogram(np.mod(theta[k].ravel(),2*np.pi),bins=12,range=(0,2*np.pi)); p=h/h.sum(); p=p[p>0]
        divs.append(-np.sum(p*np.log(p))/np.log(12))
    return {"fidelity":float(fid.mean()),"diversity":float(np.mean(divs))}
if __name__=="__main__":
    here=os.path.dirname(os.path.abspath(__file__))
    print("deep prereg sha256",hashlib.sha256(open(here+"/PREREG_DEEP.md","rb").read()).hexdigest()[:12])
    out={}
    for name,seeds in [("E",list(range(4500,4532))),("F",list(range(4600,4632)))]:
        res={"thick":run(seeds,thickness=1.5),
             "detour25":run_detour(seeds,0.25),"detour50":run_detour(seeds,0.5),
             "detour75":run_detour(seeds,0.75),"detour100":run_detour(seeds,1.0),
             "scrambled":run_detour(seeds,0.5,scrambled=True),
             "path26":run_detour(seeds,0.5,path=2.6),
             "anchor_off":run_detour(seeds,0.5,anchor=0.0),
             "allplus":run_detour(seeds,0.5,signs=(1,1,1))}
        f={k:v["fidelity"] for k,v in res.items()}
        c={"D1_replicate":f["detour50"]>=f["thick"]+0.02,"D2_geometry_specific":f["detour50"]>=f["scrambled"]+0.02,
           "D3_interior_frac":f["detour50"]>=f["detour25"] and f["detour50"]>=f["detour100"]-0.01,
           "D4_overshoot":f["path26"]<=f["detour50"]-0.02,"D5_anchor":f["detour50"]>=f["anchor_off"]+0.05,
           "D6_inversion_cost":f["allplus"]>=f["detour50"]-0.02,"D7_diversity":res["detour50"]["diversity"]>=0.50,
           "D8_gate_zero":gate_delta()==0}
        out[name]={"arms":res,"claims":c}
        print(name,f"{sum(c.values())}/8",{k:round(v,3) for k,v in f.items()},"div50",round(res["detour50"]["diversity"],3),"breaks",[k for k,v in c.items() if not v])
    json.dump(out,open(here+"/RESULTS_DEEP.json","w"),indent=2)
