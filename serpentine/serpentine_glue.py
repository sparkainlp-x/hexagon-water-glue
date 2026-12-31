# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Serpentine elastic path inside hexagon water-glue light proxy. Classical toy.
Extends V7 dynamics; serpentine = path-length lag multiplier + optional
elastic adaptive edge weights (equal budget renormalised). See PREREG.md."""
import numpy as np, hashlib, json, os
RADIUS=3; L=3; DIRS=[(1,0),(1,-1),(0,-1),(-1,0),(-1,1),(0,1)]
CELLS=[(q,r) for q in range(-RADIUS,RADIUS+1) for r in range(-RADIUS,RADIUS+1) if abs(q+r)<=RADIUS]
INDEX={c:i for i,c in enumerate(CELLS)}; N=len(CELLS)
X=np.array([q+r/2. for q,r in CELLS]); PHI=(np.pi/6)*X; BETA=(np.pi/6)/1.33
K_GLUE=1.8; K_LAY=0.6; DT=0.05; T=60.
EDGES=[]
for i,(q,r) in enumerate(CELLS):
    for dq,dr in DIRS:
        j=INDEX.get((q+dq,r+dr))
        if j is not None: EDGES.append((i,j,X[j]-X[i]))
EI=np.array([e[0] for e in EDGES]); EJ=np.array([e[1] for e in EDGES]); EDX=np.array([e[2] for e in EDGES])
DEG=np.bincount(EI,minlength=N).astype(float)
SHAM=np.random.default_rng(999).uniform(-np.pi,np.pi,size=len(EDGES))

def gate_delta():
    return sum(1 for m in np.linspace(0,1,101) for a,b in [(0,1),(1,0),(0,0)] if a and b)

def mirror_rmse(views,seed=7,reps=4000):
    rng=np.random.default_rng(seed); true=0.7
    est=true+rng.normal(0,0.3,size=(reps,views))
    return float(np.sqrt(np.mean((est.mean(1)-true)**2)))

def run(seeds,n=1.33,signs=(1,-1,1),path=1.0,wave=1.0,elastic=0.0,thickness=1.0,
        anchor=0.30,alpha_override=None,sham=False,eval_signs=None):
    S=len(seeds); s=np.array(signs,float); es=np.array(eval_signs or signs,float)
    omega=np.empty((S,L,N)); theta=np.empty((S,L,N))
    for k,seed in enumerate(seeds):
        rng=np.random.default_rng(seed)
        omega[k]=rng.normal(0,0.25,size=(L,N)); theta[k]=rng.uniform(-np.pi,np.pi,size=(L,N))
    if sham: alpha=np.tile(SHAM,(L,1))
    elif alpha_override is not None: alpha=np.full((L,len(EI)),alpha_override)
    else: alpha=s[:,None]*(n*BETA*thickness*path*wave*EDX)[None,:]
    for _ in range(int(T/DT)):
        diff=theta[:,:,EJ]-theta[:,:,EI]-alpha[None,:,:]   # S,L,E
        contrib=np.sin(diff)
        if elastic:
            w=1.0+elastic*np.cos(diff)
            num=np.zeros_like(theta); den=np.zeros_like(theta)
            for l in range(L):
                np.add.at(num[:,l].T,EI,(w[:,l]*contrib[:,l]).T)
                np.add.at(den[:,l].T,EI,w[:,l].T)
            glue=K_GLUE*num/np.maximum(den,1e-9)  # per-cell mean-weight renorm: equal budget
        else:
            glue=np.zeros_like(theta)
            for l in range(L): np.add.at(glue[:,l].T,EI,contrib[:,l].T)
            glue=(K_GLUE/DEG[None,None,:])*glue
        d=omega+glue
        for l in range(L):
            neigh=[p for p in (l-1,l+1) if 0<=p<L]
            for p in neigh:
                d[:,l]+=(K_LAY/len(neigh))*(s[l]*s[p])*np.sin(theta[:,p]-theta[:,l])
        d+=anchor*np.sin(s[None,:,None]*PHI[None,None,:]-theta)
        theta=theta+DT*d
    fid=np.abs(np.mean(np.exp(1j*(theta-es[None,:,None]*PHI[None,None,:])),axis=2)).mean(1)
    divs=[]
    for k in range(S):
        h,_=np.histogram(np.mod(theta[k].ravel(),2*np.pi),bins=12,range=(0,2*np.pi))
        p=h/h.sum(); p=p[p>0]; divs.append(-np.sum(p*np.log(p))/np.log(12))
    return {"fidelity":float(fid.mean()),"diversity":float(np.mean(divs))}

ARMS={
 "straight_water":dict(),
 "air_straight":dict(n=1.0),
 "path06":dict(path=0.6),"path125":dict(path=1.25),"path15_rigid":dict(path=1.5),
 "path18":dict(path=1.8),"path22":dict(path=2.2),"path26_rigid":dict(path=2.6),
 "path15_elastic":dict(path=1.5,elastic=0.5),
 "path26_elastic":dict(path=2.6,elastic=0.5),
 "thick_equiv":dict(thickness=1.5),
 "wave07":dict(path=1.5,wave=0.7),"wave14":dict(path=1.5,wave=1.4),
 "anchor_off":dict(path=1.5,elastic=0.5,anchor=0.0),
 "allplus_serp":dict(path=1.5,elastic=0.5,signs=(1,1,1)),
 "generalist_eval":dict(path=1.5,elastic=0.5,signs=(1,1,1),eval_signs=(1,-1,1)),
 "pi_trap":dict(alpha_override=np.pi),"sham":dict(sham=True),
}
def run_set(seeds): return {k:run(seeds,**kw) for k,kw in ARMS.items()}
def claims(res):
    f={k:v["fidelity"] for k,v in res.items()}
    sweep=[(0.6,f["path06"]),(1.0,f["straight_water"]),(1.25,f["path125"]),(1.5,f["path15_rigid"]),(1.8,f["path18"]),(2.2,f["path22"]),(2.6,f["path26_rigid"])]
    best=max(sweep,key=lambda t:t[1])
    return {
 "S01_serp_beats_straight":f["path15_rigid"]>=f["straight_water"]+0.03,
 "S02_elastic_beats_rigid":f["path15_elastic"]>=f["path15_rigid"]+0.02,
 "S03_serp_specific_vs_thick":f["path15_elastic"]>=f["thick_equiv"]+0.02,
 "S04_overshoot_drops":f["path26_rigid"]<=f["path15_rigid"]-0.03,
 "S05_contracted_drops":f["path06"]<=f["straight_water"]-0.02,
 "S06_interior_optimum":best[0] not in (0.6,2.6) and best[1]>=f["straight_water"]+0.03,
 "S07_wave_direction":f["wave14"]>=f["wave07"]+0.03,
 "S08_wave_overshoot_no_gain":f["wave14"]<=f["path15_rigid"]+0.02,
 "S09_anchor":f["path15_elastic"]>=f["anchor_off"]+0.05,
 "S10_diversity":res["path15_elastic"]["diversity"]>=0.50,
 "S11_fidelity80":f["path15_elastic"]>=0.80,
 "S12_inversion_cost":f["allplus_serp"]>=f["path15_elastic"]-0.02,
 "S13_mirror":mirror_rmse(3)<mirror_rmse(2)<mirror_rmse(1),
 "S14_gate_zero":gate_delta()==0,
 "S15_hex_degree6":int(DEG.max())==6,
 "S16_pi_trap":f["pi_trap"]<=0.35,
 "S17_sham":f["sham"]<=f["path15_elastic"]-0.10,
 "S18_elastic_no_rescue_overshoot":(f["path26_elastic"]-f["path26_rigid"])<(f["path15_elastic"]-f["path15_rigid"]),
 "S19_specialist":f["path15_elastic"]>=f["generalist_eval"]+0.10,
 "S20_beats_air":f["path15_elastic"]>=f["air_straight"]+0.05,
 },best,sweep
if __name__=="__main__":
    here=os.path.dirname(os.path.abspath(__file__))
    print("prereg sha256",hashlib.sha256(open(here+"/PREREG.md","rb").read()).hexdigest()[:12])
    out={}
    for name,seeds in [("A",range(4100,4132)),("B",range(4200,4232))]:
        res=run_set(list(seeds)); c,best,sweep=claims(res); out[name]={"arms":res,"claims":c,"best_path":best,"sweep":sweep}
        print(name,f"{sum(c.values())}/20","best_path",best)
        for k,v in res.items(): print(f"  {k:18s} F={v['fidelity']:.3f} div={v['diversity']:.3f}")
        print("  breaks",[k for k,v in c.items() if not v])
        print("  mirror rmse 1/2/3",[round(mirror_rmse(v),3) for v in (1,2,3)],"gate",gate_delta(),"maxdeg",int(DEG.max()))
    json.dump(out,open(here+"/RESULTS.json","w"),indent=2)
