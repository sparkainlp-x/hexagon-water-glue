# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Make-100 deep: detour routing x all previous mechanisms. See PREREG_MAKE100.md.
Classical toy; labels are knobs; no bee/water/light/consciousness claim."""
import numpy as np, hashlib, json, os
from serpentine_glue import CELLS,INDEX,X,PHI,BETA,EI,EJ,EDX,DEG,N,L,K_GLUE,K_LAY,DT,T,gate_delta,mirror_rmse
DIRS=[(1,0),(1,-1),(0,-1),(-1,0),(-1,1),(0,1)]
def step_edges(k):
    E=[]
    for i,(q,r) in enumerate(CELLS):
        for dq,dr in DIRS:
            j=INDEX.get((q+k*dq,r+k*dr))
            if j is not None: E.append((i,j,X[j]-X[i]))
    ei=np.array([e[0] for e in E]); ej=np.array([e[1] for e in E]); ex=np.array([e[2] for e in E])
    deg=np.maximum(np.bincount(ei,minlength=N).astype(float),1)
    return ei,ej,ex,deg
E2=step_edges(2); E3=step_edges(3)
HOUSE=np.array([(q-r)%3 for q,r in CELLS])
GATE2=(HOUSE[E2[0]]==HOUSE[E2[1]]); GATE3=(HOUSE[E3[0]]==HOUSE[E3[1]])
BOUNDARY=(DEG<6).astype(float)
# bent 2-step detour paths i->m->j (m neighbour, j neighbour of m, j!=i)
_bent=[]
for i,(q,r) in enumerate(CELLS):
    for dq,dr in DIRS:
        m=INDEX.get((q+dq,r+dr))
        if m is None: continue
        mq,mr=CELLS[m]
        for dq2,dr2 in DIRS:
            j=INDEX.get((mq+dq2,mr+dr2))
            if j is not None and j!=i: _bent.append((i,j,m,X[j]-X[i]))
BI=np.array([e[0] for e in _bent]); BJ=np.array([e[1] for e in _bent]); BM=np.array([e[2] for e in _bent]); BX=np.array([e[3] for e in _bent])
BDEG=np.maximum(np.bincount(BI,minlength=N).astype(float),1)
BGATE=(HOUSE[BM]==HOUSE[BI])

def run2(seeds,frac2=0.5,frac3=0.0,path=1.5,n=1.33,signs=(1,-1,1),eval_signs=None,
         gated=False,tailored=False,shuffled=False,adaptive=False,layer_fracs=None,
         offset=0.0,mirror_learned=False,anchor=0.30,frame=False,home_shift=0.0,
         adaptive_home=False,schedule=None,scales=None,silence=False,resonance=None,
         kai_period=None,layer_couple=None,elastic=0.0,frac_bent=0.0,bent_gated=False,consent_gate=False):
    S=np.array(signs,float); es=np.array(eval_signs or signs,float); Sn=len(seeds)
    omega=np.empty((Sn,L,N)); theta=np.empty((Sn,L,N))
    for k,seed in enumerate(seeds):
        r=np.random.default_rng(seed); omega[k]=r.normal(0,0.25,size=(L,N)); theta[k]=r.uniform(-np.pi,np.pi,size=(L,N))
    # per-cell detour fraction (mean preserved)
    if layer_fracs is not None:
        fcell=np.broadcast_to(np.array(layer_fracs)[None,:,None],(Sn,L,N)).copy(); f3cell=np.zeros_like(fcell)
    elif tailored or shuffled:
        need=np.abs(omega); 
        if shuffled: need=np.random.default_rng(4242).permutation(need.ravel()).reshape(need.shape)
        fcell=np.clip(frac2*need/need.mean(axis=2,keepdims=True),0.02,0.95)
        fcell=fcell*(frac2/fcell.mean(axis=2,keepdims=True)); f3cell=np.full_like(fcell,frac3)
    else:
        fcell=np.full((Sn,L,N),frac2); f3cell=np.full((Sn,L,N),frac3)
    # mirror learned offset: 3 noisy views of true offset, subtract estimate
    off=offset
    if mirror_learned and offset:
        est=offset+np.random.default_rng(31337).normal(0,0.05,size=3).mean(); off=offset-est
    def alphas(p):
        a1=S[:,None]*(n*BETA*p*EDX)[None,:]+off
        a2=S[:,None]*(n*BETA*p*E2[2])[None,:]+off
        a3=S[:,None]*(n*BETA*p*E3[2])[None,:]+off
        return a1,a2,a3
    a1,a2,a3=alphas(path)
    anch_w=BOUNDARY/BOUNDARY.mean() if frame else np.ones(N)  # equal total budget
    steps=int(T/DT)
    for step in range(steps):
        t=step*DT
        if schedule is not None:
            p=schedule[0]+(schedule[1]-schedule[0])*min(t/30.0,1.0); a1,a2,a3=alphas(p)
        home=PHI+(home_shift if (home_shift and t>=30 and adaptive_home) else 0.0)
        # coupling budget modulation, mean-preserving
        kmult=1.0
        if silence: kmult=0.0 if (t%6.0)>=4.0 else 1.5
        if resonance is not None: kmult=1.0+0.4*np.sin(2*np.pi*resonance*t/10.0)
        f2=fcell; f3=f3cell
        if kai_period: f2=np.clip(fcell+0.25*np.sin(2*np.pi*t/kai_period),0.02,0.95)
        def comp(ei,ej,alpha,deg,gate=None):
            c=np.sin(theta[:,:,ej]-theta[:,:,ei]-alpha[None])
            if scales is not None:
                c=np.mean([np.sin(theta[:,:,ej]-theta[:,:,ei]-alpha[None]*sc) for sc in scales],axis=0)
            if elastic: c=c*(1.0+elastic*np.cos(theta[:,:,ej]-theta[:,:,ei]-alpha[None]))
            if gate is not None: c=c*gate[None,None,:]
            g=np.zeros_like(theta)
            for l in range(L): np.add.at(g[:,l].T,ei,c[:,l].T)
            d=deg.copy()
            if gate is not None:
                d=np.maximum(np.bincount(ei,weights=gate.astype(float),minlength=N),1)
            return (K_GLUE/d[None,None,:])*g
        g1=comp(EI,EJ,a1,DEG)
        _cg=np.random.default_rng(2027).random(len(E2[0]))<0.5 if consent_gate else None
        g2=comp(E2[0],E2[1],a2,E2[3],_cg if consent_gate else (GATE2 if gated else None))
        glue=(1-f2-f3-frac_bent)*g1+f2*g2
        if frac_bent:
            ab=S[:,None]*(n*BETA*path*BX)[None,:]+off
            glue=glue+frac_bent*comp(BI,BJ,ab,BDEG,BGATE if bent_gated else None)
        if frac3 or np.any(f3>0):
            g3=comp(E3[0],E3[1],a3,E3[3],GATE3 if gated else None); glue=glue+f3*g3
        glue=kmult*glue
        if adaptive:
            # neighbour disagreement proxy -> raise detour frac where direct glue weak
            disagree=np.clip(1.0-np.abs(g1)/K_GLUE,0,1)
            fcell=np.clip(fcell+0.002*(disagree-0.5),0.05,0.9)
            fcell=fcell*(frac2/np.maximum(fcell.mean(axis=2,keepdims=True),1e-9))
        d=omega+glue
        lc=K_LAY if layer_couple is None else layer_couple
        for l in range(L):
            neigh=[p for p in (l-1,l+1) if 0<=p<L]
            for p in neigh: d[:,l]+=(lc/len(neigh))*(S[l]*S[p])*np.sin(theta[:,p]-theta[:,l])
        d+=anchor*anch_w[None,None,:]*np.sin(S[None,:,None]*home[None,None,:]-theta)
        theta=theta+DT*d
    eval_home=PHI+(home_shift if home_shift else 0.0)
    fid=np.abs(np.mean(np.exp(1j*(theta-es[None,:,None]*eval_home[None,None,:])),axis=2)).mean(1)
    divs=[]
    for k in range(Sn):
        h,_=np.histogram(np.mod(theta[k].ravel(),2*np.pi),bins=12,range=(0,2*np.pi)); p=h/h.sum(); p=p[p>0]
        divs.append(-np.sum(p*np.log(p))/np.log(12))
    pfid=np.real(np.mean(np.exp(1j*(theta-es[None,:,None]*eval_home[None,None,:])),axis=2)).mean(1)
    return {"fidelity":float(fid.mean()),"phase_fidelity":float(pfid.mean()),"diversity":float(np.mean(divs))}

def analytic():
    ppv=lambda p,se=.9,sp=.99: se*p/(se*p+(1-sp)*(1-p))
    rng=np.random.default_rng(11); x=rng.normal(0,1,64)
    contig=np.abs(np.mean(np.exp(1j*x[:16]))); strided=np.abs(np.mean(np.exp(1j*x[::4])))
    vals=np.concatenate([rng.normal(0,0.1,9),[5.0,-5.0,5.0]])
    order_delta=abs(np.sum(np.sin(x))-np.sum(np.sin(x[::-1])))
    return {"ppv_rare":ppv(0.001),"ppv_common":ppv(0.05),
            "calib":[mirror_rmse(v) for v in (1,2,3)],
            "frag_contig":float(contig),"frag_strided":float(strided),
            "byz_mean_err":float(abs(vals.mean())),"byz_median_err":float(abs(np.median(vals))),
            "order_delta":float(order_delta),"gate":gate_delta(),"maxdeg":int(DEG.max()),
            "gated_frac2":float(GATE2.mean()),"n_e2":len(E2[0]),"n_e3":len(E3[0])}

def arms(seeds,learned_frac,spaced):
    A={}
    A["detour50"]=run2(seeds,frac2=0.5); A["detour75"]=run2(seeds,frac2=0.75)
    A["detour3_50"]=run2(seeds,frac2=0.0,frac3=0.5)
    A["mix23"]=run2(seeds,frac2=0.35,frac3=0.35)
    A["learned_frac"]=run2(seeds,frac2=learned_frac)
    A["adaptive_frac"]=run2(seeds,frac2=0.5,adaptive=True)
    A["gated_detour"]=run2(seeds,frac2=0.5,gated=True)
    A["tailored_frac"]=run2(seeds,frac2=0.5,tailored=True)
    A["shuffled_need"]=run2(seeds,frac2=0.5,shuffled=True)
    A["specialist_frac"]=run2(seeds,layer_fracs=[0.75,0.5,0.75])
    A["uniform667"]=run2(seeds,frac2=2/3)
    A["generalist_eval"]=run2(seeds,frac2=0.5,signs=(1,1,1),eval_signs=(1,-1,1))
    A["mirror_blind"]=run2(seeds,frac2=0.5,offset=0.30)
    A["mirror_learned"]=run2(seeds,frac2=0.5,offset=0.30,mirror_learned=True)
    A["anchor_rigid"]=run2(seeds,frac2=0.5,home_shift=0.8)
    A["anchor_adaptive"]=run2(seeds,frac2=0.5,home_shift=0.8,adaptive_home=True)
    A["frame_anchor"]=run2(seeds,frac2=0.5,frame=True)
    A["vargeo_schedule"]=run2(seeds,frac2=0.5,schedule=(0.6,1.5))
    A["overshoot_schedule"]=run2(seeds,frac2=0.5,schedule=(0.6,2.6))
    A["spaced_scales"]=run2(seeds,frac2=0.5,scales=spaced)
    A["uniform_scales"]=run2(seeds,frac2=0.5,scales=(0.8,1.0,1.2))
    A["silence_reset"]=run2(seeds,frac2=0.5,silence=True)
    A["elastic_resonance"]=run2(seeds,frac2=0.5,resonance=1.0,elastic=0.3)
    A["off_resonance"]=run2(seeds,frac2=0.5,resonance=2.7,elastic=0.3)
    A["kai_periodic"]=run2(seeds,frac2=0.5,kai_period=24.0)
    A["kai_wrong"]=run2(seeds,frac2=0.5,kai_period=7.0)
    A["cern_gated"]=run2(seeds,frac2=0.5,layer_couple=0.3)
    A["cern_ungated"]=run2(seeds,frac2=0.5,layer_couple=1.8,anchor=0.0)
    for nv in (1.0,1.33,1.5,2.0): A[f"n_{nv}"]=run2(seeds,frac2=0.5,n=nv)
    A["combo_all"]=run2(seeds,frac2=0.65,gated=True,tailored=True,offset=0.30,mirror_learned=True,frame=True)
    return A

def claims(A,an):
    f={k:v["fidelity"] for k,v in A.items()}
    best_n=max((1.0,1.33,1.5,2.0),key=lambda nv:f[f"n_{nv}"])
    return {
     "M01_detour3":f["detour3_50"]>=f["detour50"]+0.01,
     "M02_mix23":f["mix23"]>=f["detour50"]+0.01,
     "M03_learned_frac":f["learned_frac"]>=f["detour50"]+0.01,
     "M04_adaptive_frac":f["adaptive_frac"]>=f["detour50"]+0.01,
     "M05_gated":f["gated_detour"]>=f["detour50"]+0.01,
     "M06_tailored":f["tailored_frac"]>=f["detour50"]+0.01 and f["tailored_frac"]>f["shuffled_need"],
     "M07_specialist_frac":f["specialist_frac"]>=f["uniform667"]+0.01,
     "M08_specialist_generalist":f["detour50"]>=f["generalist_eval"]+0.10,
     "M09_mirror_learned":f["mirror_learned"]>=f["mirror_blind"]+0.03,
     "M10_anchor_adaptive":f["anchor_adaptive"]>=f["anchor_rigid"]+0.03,
     "M11_frame":f["frame_anchor"]>=f["detour50"]+0.01,
     "M12_vargeo":f["vargeo_schedule"]>=f["detour50"]+0.01,
     "M13_overshoot":f["overshoot_schedule"]<=f["vargeo_schedule"]-0.02,
     "M14_spaced":f["spaced_scales"]>=f["uniform_scales"]+0.01,
     "M15_silence":f["silence_reset"]>=f["detour50"]+0.01,
     "M16_resonance":f["elastic_resonance"]>=f["off_resonance"]+0.01,
     "M17_kai":f["kai_periodic"]>=f["detour50"]+0.01 and f["kai_periodic"]>=f["kai_wrong"],
     "M18_cern_gated":f["cern_gated"]>=f["cern_ungated"]+0.02,
     "M19_refraction":best_n in (1.33,1.5) and f[f"n_{best_n}"]>=f["n_1.0"]+0.02,
     "M20_combo":f["combo_all"]>=f["detour50"]+0.02},best_n

if __name__=="__main__":
    here=os.path.dirname(os.path.abspath(__file__))
    print("make100 prereg sha256",hashlib.sha256(open(here+"/PREREG_MAKE100.md","rb").read()).hexdigest()[:12])
    train=list(range(5000,5016))
    grid={fr:run2(train,frac2=fr)["fidelity"] for fr in (0.25,0.5,0.65,0.75,0.9)}
    learned=max(grid,key=grid.get); print("train frac grid",{k:round(v,3) for k,v in grid.items()},"learned",learned)
    sgrid={str(sc):run2(train,frac2=0.5,scales=sc)["fidelity"] for sc in [(0.8,1.0,1.2),(0.6,1.0,1.4),(0.9,1.0,1.1),(0.7,1.05,1.3)]}
    spaced=eval(max(sgrid,key=sgrid.get)); print("train scales",{k:round(v,3) for k,v in sgrid.items()},"spaced",spaced)
    an=analytic(); print("analytic",{k:(round(v,4) if isinstance(v,float) else v) for k,v in an.items()})
    out={"learned_frac":learned,"spaced":spaced,"analytic":an}
    for name,seeds in [("G",list(range(5100,5132))),("H",list(range(5200,5232)))]:
        A=arms(seeds,learned,spaced); c,best_n=claims(A,an); out[name]={"arms":A,"claims":c,"best_n":best_n}
        print(name,f"{sum(c.values())}/20","best_n",best_n)
        for k,v in sorted(A.items(),key=lambda kv:-kv[1]["fidelity"]): print(f"  {k:20s} F={v['fidelity']:.3f} div={v['diversity']:.3f}")
        print("  breaks",[k for k,v in c.items() if not v])
    json.dump(out,open(here+"/RESULTS_MAKE100.json","w"),indent=2)
