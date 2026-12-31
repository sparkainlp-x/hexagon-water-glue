# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Elasticity x geometric expansion. See PREREG.md. Classical toy only."""
import numpy as np, hashlib, json, os
from serpentine_glue import CELLS,INDEX,X,PHI,BETA,EI,EJ,EDX,DEG,N,L,K_GLUE,DT,T,gate_delta
from make100 import E2,E3
S=np.array([1.,-1,1]); NREF=1.33

def run(seeds,p0=1.1,pstar=1.1,mode="fixed",k=0.8,zeta=0.15,lc=0.0,frac2=0.5,frac3=0.0,
        elastic_w=0.0,anchor=0.30,noise=0.25,frac_spring=False,force_period=None,
        eval_signs=None,signs=(1,-1,1)):
    s=np.array(signs,float); es=np.array(eval_signs or signs,float); Sn=len(seeds)
    omega=np.empty((Sn,L,N)); theta=np.empty((Sn,L,N))
    for i,seed in enumerate(seeds):
        r=np.random.default_rng(seed); omega[i]=r.normal(0,noise,(L,N)); theta[i]=r.uniform(-np.pi,np.pi,(L,N))
    p,vel=p0,0.0; f, fvel=(0.1,0.0) if frac_spring else (frac2,0.0)
    steps=int(T/DT); samples=[]; 
    def comp(ei,ej,ex,deg,path):
        alpha=s[:,None]*(NREF*BETA*path*ex)[None,:]
        diff=theta[:,:,ej]-theta[:,:,ei]-alpha[None]
        c=np.sin(diff)
        if elastic_w:
            w=1.0+elastic_w*np.cos(diff); num=np.zeros_like(theta); den=np.zeros_like(theta)
            for l in range(L):
                np.add.at(num[:,l].T,ei,(w[:,l]*c[:,l]).T); np.add.at(den[:,l].T,ei,w[:,l].T)
            return K_GLUE*num/np.maximum(den,1e-9)
        g=np.zeros_like(theta)
        for l in range(L): np.add.at(g[:,l].T,ei,c[:,l].T)
        return (K_GLUE/deg[None,None,:])*g
    for step in range(steps):
        t=step*DT
        if mode=="linear": p=p0+(pstar-p0)*min(t/30.,1.)
        elif mode=="spring":
            tgt=pstar+(0.3*np.sin(2*np.pi*t/force_period) if force_period else 0.0)
            acc=-k*(p-tgt)-2*zeta*np.sqrt(k)*vel; vel+=DT*acc; p+=DT*vel
        if frac_spring:
            acc=-k*(f-0.7)-2*zeta*np.sqrt(k)*fvel; fvel+=DT*acc; f=float(np.clip(f+DT*fvel,0.02,0.95))
        g1=comp(EI,EJ,EDX,DEG,p); g2=comp(E2[0],E2[1],E2[2],E2[3],p)
        glue=(1-f-frac3)*g1+f*g2
        if frac3: glue=glue+frac3*comp(E3[0],E3[1],E3[2],E3[3],p)
        d=omega+glue
        for l in range(L):
            neigh=[q for q in (l-1,l+1) if 0<=q<L]
            for q in neigh: d[:,l]+=(lc/len(neigh))*(s[l]*s[q])*np.sin(theta[:,q]-theta[:,l])
        d+=anchor*np.sin(s[None,:,None]*PHI[None,None,:]-theta)
        theta=theta+DT*d
        if step%40==39:
            samples.append(np.abs(np.mean(np.exp(1j*(theta-es[None,:,None]*PHI[None,None,:])),axis=2)).mean(1))
    samp=np.array(samples)  # samples x seeds
    fid=samp[-1]; auc=samp.mean(0)
    t90=np.array([ (np.argmax(samp[:,i]>=0.90) if np.any(samp[:,i]>=0.90) else 30) for i in range(Sn)],float)
    divs=[]
    for i in range(Sn):
        h,_=np.histogram(np.mod(theta[i].ravel(),2*np.pi),bins=12,range=(0,2*np.pi)); pp=h/h.sum(); pp=pp[pp>0]
        divs.append(-np.sum(pp*np.log(pp))/np.log(12))
    return {"fidelity":float(fid.mean()),"auc":float(auc.mean()),"t90":float(t90.mean()),
            "diversity":float(np.mean(divs)),"p_final":float(p)}

def arms(seeds):
    A={}
    A["fixed_contracted"]=run(seeds,p0=0.6)
    A["fixed_opt"]=run(seeds,p0=1.1)
    A["fixed_detour"]=run(seeds,p0=1.5,lc=0.6,frac2=0.35,frac3=0.35)
    A["linear_expand"]=run(seeds,p0=0.6,pstar=1.1,mode="linear")
    for k in (0.05,0.2,0.8,3.2): A[f"spring_k{k}"]=run(seeds,p0=0.6,pstar=1.1,mode="spring",k=k)
    for z in (0.05,0.5,1.0,2.0): A[f"spring_z{z}"]=run(seeds,p0=0.6,pstar=1.1,mode="spring",k=0.8,zeta=z)
    A["spring_overshoot"]=run(seeds,p0=0.6,pstar=2.6,mode="spring",k=0.8)
    A["spring_from_opt"]=run(seeds,p0=1.1,pstar=1.1,mode="spring",k=0.8)
    A["elastic_w"]=run(seeds,p0=1.1,elastic_w=0.5)
    A["elastic_w_spring"]=run(seeds,p0=0.6,pstar=1.1,mode="spring",k=0.8,elastic_w=0.5)
    A["frac_spring"]=run(seeds,p0=1.1,frac_spring=True)
    est=1.1+np.random.default_rng(777).normal(0,0.15,3).mean()
    A["mirror_calib"]=run(seeds,p0=0.6,pstar=float(est),mode="spring",k=0.8)
    A["mirror_blind"]=run(seeds,p0=0.6,pstar=1.4,mode="spring",k=0.8)
    A["resonance"]=run(seeds,p0=0.6,pstar=1.1,mode="spring",k=0.8,force_period=7.0)
    A["off_resonance"]=run(seeds,p0=0.6,pstar=1.1,mode="spring",k=0.8,force_period=2.3)
    H=dict(noise=0.55,anchor=0.12)
    A["hard_fixed_opt"]=run(seeds,p0=1.1,**H)
    A["hard_linear"]=run(seeds,p0=0.6,pstar=1.1,mode="linear",**H)
    A["hard_spring"]=run(seeds,p0=0.6,pstar=1.1,mode="spring",k=0.8,**H)
    A["hard_spring_soft"]=run(seeds,p0=0.6,pstar=1.1,mode="spring",k=0.05,**H)
    A["hard_elastic_w"]=run(seeds,p0=1.1,elastic_w=0.5,**H)
    A["hard_combo"]=run(seeds,p0=0.6,pstar=1.1,mode="spring",k=0.8,elastic_w=0.5,frac2=0.35,frac3=0.35,**H)
    A["hard_fixed_detour"]=run(seeds,p0=1.5,lc=0.6,frac2=0.35,frac3=0.35,**H)
    A["anchor_off"]=run(seeds,p0=0.6,pstar=1.1,mode="spring",k=0.8,anchor=0.0)
    A["generalist_eval"]=run(seeds,p0=0.6,pstar=1.1,mode="spring",k=0.8,signs=(1,1,1),eval_signs=(1,-1,1))
    A["_mirror_est"]=float(est)
    return A

def claims(A):
    f={k:v["fidelity"] for k,v in A.items() if isinstance(v,dict)}
    a={k:v["auc"] for k,v in A.items() if isinstance(v,dict)}
    ks=(0.05,0.2,0.8,3.2); best_k=max(ks,key=lambda k:a[f"spring_k{k}"])
    zs=(0.05,0.15,0.5,1.0,2.0)
    zauc={0.15:a["spring_k0.8"],0.05:a["spring_z0.05"],0.5:a["spring_z0.5"],1.0:a["spring_z1.0"],2.0:a["spring_z2.0"]}
    best_z=max(zs,key=lambda z:zauc[z]); sb=a[f"spring_k{best_k}"]; sbf=f[f"spring_k{best_k}"]
    return {
     "E01_spring_vs_contracted":sbf>=f["fixed_contracted"]+0.03,
     "E02_spring_vs_fixed_opt_final":sbf>=f["fixed_opt"]+0.01,
     "E03_spring_auc_vs_fixed":sb>=a["fixed_opt"]+0.01,
     "E04_spring_auc_vs_linear":sb>=a["linear_expand"]+0.01,
     "E05_interior_k":best_k not in (0.05,3.2),
     "E06_interior_zeta":best_z in (0.15,0.5,1.0) and zauc[best_z]>=zauc[2.0]+0.005,
     "E07_overshoot_drops":f["spring_overshoot"]<=f["spring_k0.8"]-0.03,
     "E08_noop_control":abs(f["spring_from_opt"]-f["fixed_opt"])<=0.005,
     "E09_elastic_w":f["elastic_w"]>=f["fixed_opt"]+0.01,
     "E10_interaction_auc":a["elastic_w_spring"]>=a["spring_k0.8"]+0.01,
     "E11_frac_spring_auc":a["frac_spring"]>=a["fixed_opt"]+0.01,
     "E12_mirror_calib":f["mirror_calib"]>=f["mirror_blind"]+0.01,
     "E13_resonance_auc":a["resonance"]>=a["off_resonance"]+0.01,
     "E14_hard_spring_final":f["hard_spring"]>=f["hard_fixed_opt"]+0.01,
     "E15_hard_spring_auc_vs_linear":a["hard_spring"]>=a["hard_linear"]+0.01,
     "E16_hard_combo":f["hard_combo"]>=f["hard_fixed_detour"]+0.01,
     "E17_hard_elastic_w":f["hard_elastic_w"]>=f["hard_fixed_opt"]+0.01,
     "E18_anchor":f["spring_k0.8"]>=f["anchor_off"]+0.02,
     "E19_specialist":f["spring_k0.8"]>=f["generalist_eval"]+0.10,
     "E20_gate_diversity":gate_delta()==0 and A["spring_k0.8"]["diversity"]>=0.5,
    },best_k,best_z

if __name__=="__main__":
    here=os.path.dirname(os.path.abspath(__file__))
    print("prereg sha256",hashlib.sha256(open(here+"/PREREG.md","rb").read()).hexdigest()[:12])
    out={}
    for name,seeds in [("A",list(range(7100,7132))),("B",list(range(7200,7232)))]:
        A=arms(seeds); c,bk,bz=claims(A); out[name]={"arms":A,"claims":c,"best_k":bk,"best_zeta":bz}
        print(name,f"{sum(c.values())}/20 best_k={bk} best_zeta={bz} mirror_est={A['_mirror_est']:.3f}")
        for kk,v in sorted(((k,v) for k,v in A.items() if isinstance(v,dict)),key=lambda kv:-kv[1]["auc"]):
            print(f"  {kk:20s} F={v['fidelity']:.3f} AUC={v['auc']:.3f} t90={v['t90']:.1f} div={v['diversity']:.3f}")
        print("  breaks",[k for k,v in c.items() if not v])
    json.dump(out,open(here+"/RESULTS.json","w"),indent=2)
