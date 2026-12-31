# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Make-100 repair. See PREREG_MAKE100_REPAIR.md. Classical toy only."""
import numpy as np, hashlib, json, os
from make100 import run2, BGATE, BI
def arms(seeds):
    A={}
    A["detour50"]=run2(seeds,frac2=0.5)
    A["bent_gated"]=run2(seeds,frac2=0.0,frac_bent=0.5,bent_gated=True)
    A["bent_ungated"]=run2(seeds,frac2=0.0,frac_bent=0.5)
    A["lc0"]=run2(seeds,frac2=0.5,layer_couple=0.0)
    A["lc015"]=run2(seeds,frac2=0.5,layer_couple=0.15)
    A["lc03"]=run2(seeds,frac2=0.5,layer_couple=0.3)
    for p in (0.9,1.1,1.3): A[f"path{p}"]=run2(seeds,frac2=0.5,path=p)
    A["n1_p15"]=run2(seeds,frac2=0.5,n=1.0,path=1.5)
    A["n133_p1128"]=run2(seeds,frac2=0.5,n=1.33,path=1.128)
    A["anchor_rigid"]=run2(seeds,frac2=0.5,home_shift=0.8)
    A["anchor_adaptive"]=run2(seeds,frac2=0.5,home_shift=0.8,adaptive_home=True)
    for fr in (0.5,1.0,2.7,5.0): A[f"mod{fr}"]=run2(seeds,frac2=0.5,resonance=fr)
    A["mix23"]=run2(seeds,frac2=0.35,frac3=0.35)
    A["combo_fixed"]=run2(seeds,frac2=0.35,frac3=0.35,layer_couple=0.3,path=1.1,offset=0.30,mirror_learned=True)
    A["combo_no_mirror"]=run2(seeds,frac2=0.35,frac3=0.35,layer_couple=0.3,path=1.1)
    return A
def frag():
    rng=np.random.default_rng(99); c=[];s=[]
    for _ in range(200):
        x=rng.normal(0,1,64); c.append(abs(np.mean(np.exp(1j*x[:16])))); s.append(abs(np.mean(np.exp(1j*x[::4]))))
    return float(np.mean(c)),float(np.mean(s))
if __name__=="__main__":
    here=os.path.dirname(os.path.abspath(__file__))
    print("repair100 prereg sha256",hashlib.sha256(open(here+"/PREREG_MAKE100_REPAIR.md","rb").read()).hexdigest()[:12],
          "bent edges",len(BI),"gated frac",round(float(BGATE.mean()),3))
    fc,fs=frag(); print("frag contig/strided",round(fc,3),round(fs,3))
    out={"frag":[fc,fs]}
    for name,seeds in [("I",list(range(5300,5332))),("J",list(range(5400,5432)))]:
        A=arms(seeds); f={k:v["fidelity"] for k,v in A.items()}
        best_path=max((0.9,1.1,1.3),key=lambda p:f[f"path{p}"])
        best_mod=max((0.5,1.0,2.7,5.0),key=lambda fr:f[f"mod{fr}"])
        c={"R01_bent_gated":f["bent_gated"]>=f["detour50"]+0.01,
           "R02_bent_ungated":f["bent_ungated"]>=f["detour50"]+0.01,
           "R03_gated_vs_ungated":f["bent_gated"]>=f["bent_ungated"]+0.005,
           "R04_lc0":f["lc0"]>=f["detour50"]+0.02,
           "R05_path_opt":f[f"path{best_path}"]>=f["detour50"]+0.01,
           "R06_equivalence":abs(f["n1_p15"]-f["n133_p1128"])<0.005,
           "R07_phase_anchor":A["anchor_adaptive"]["phase_fidelity"]>=A["anchor_rigid"]["phase_fidelity"]+0.03,
           "R08_modulation":f[f"mod{best_mod}"]>=f["detour50"]+0.01,
           "R09_mix23_replicate":f["mix23"]>=f["detour50"]+0.005,
           "R10_combo":f["combo_fixed"]>=f["detour50"]+0.02,
           "R11_combo_vs_mix":f["combo_fixed"]>=f["mix23"]+0.01,
           "R12_fragment":fs>fc}
        out[name]={"arms":A,"claims":c,"best_path":best_path,"best_mod":best_mod}
        print(name,f"{sum(c.values())}/12","best_path",best_path,"best_mod",best_mod)
        for k,v in sorted(A.items(),key=lambda kv:-kv[1]["fidelity"]):
            print(f"  {k:18s} F={v['fidelity']:.3f} phaseF={v['phase_fidelity']:.3f} div={v['diversity']:.3f}")
        print("  breaks",[k for k,v in c.items() if not v])
    json.dump(out,open(here+"/RESULTS_MAKE100_REPAIR.json","w"),indent=2)
