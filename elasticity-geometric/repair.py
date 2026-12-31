# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Repair factorial. See PREREG_REPAIR.md. Classical toy only."""
import hashlib,json,os
from elastgeo import run
H=dict(noise=0.55,anchor=0.12)
def arms(seeds):
    A={}
    A["fixed_frac50"]=run(seeds,p0=1.1,**H)
    A["fixed_mix23"]=run(seeds,p0=1.1,frac2=0.35,frac3=0.35,**H)
    A["elastic_frac50"]=run(seeds,p0=1.1,elastic_w=0.5,**H)
    A["elastic_mix23_fixed"]=run(seeds,p0=1.1,elastic_w=0.5,frac2=0.35,frac3=0.35,**H)
    A["spring_frac50"]=run(seeds,p0=0.6,pstar=1.1,mode="spring",k=0.8,**H)
    A["spring_mix23"]=run(seeds,p0=0.6,pstar=1.1,mode="spring",k=0.8,frac2=0.35,frac3=0.35,**H)
    A["spring_elastic_frac50"]=run(seeds,p0=0.6,pstar=1.1,mode="spring",k=0.8,elastic_w=0.5,**H)
    A["combo"]=run(seeds,p0=0.6,pstar=1.1,mode="spring",k=0.8,elastic_w=0.5,frac2=0.35,frac3=0.35,**H)
    A["linear_combo"]=run(seeds,p0=0.6,pstar=1.1,mode="linear",elastic_w=0.5,frac2=0.35,frac3=0.35,**H)
    A["combo_stiff"]=run(seeds,p0=0.6,pstar=1.1,mode="spring",k=3.2,elastic_w=0.5,frac2=0.35,frac3=0.35,**H)
    A["combo_soft"]=run(seeds,p0=0.6,pstar=1.1,mode="spring",k=0.05,elastic_w=0.5,frac2=0.35,frac3=0.35,**H)
    A["std_fixed_opt"]=run(seeds,p0=1.1)
    A["std_combo"]=run(seeds,p0=0.6,pstar=1.1,mode="spring",k=0.8,elastic_w=0.5,frac2=0.35,frac3=0.35)
    return A
if __name__=="__main__":
    here=os.path.dirname(os.path.abspath(__file__))
    print("repair prereg sha256",hashlib.sha256(open(here+"/PREREG_REPAIR.md","rb").read()).hexdigest()[:12])
    out={}
    for name,seeds in [("C",list(range(7300,7332))),("D",list(range(7400,7432)))]:
        A=arms(seeds); f={k:v["fidelity"] for k,v in A.items()}; a={k:v["auc"] for k,v in A.items()}
        singles=["fixed_mix23","elastic_frac50","spring_frac50"]
        c={"R01_true_interaction":f["combo"]>=max(f[s] for s in singles)+0.01,
           "R02_vs_fixed_mix23":f["combo"]>=f["fixed_mix23"]+0.01,
           "R03_spring_contributes":f["combo"]>=f["elastic_mix23_fixed"]+0.01,
           "R04_elastic_contributes":f["combo"]>=f["spring_mix23"]+0.01,
           "R05_mix23_main":f["fixed_mix23"]>=f["fixed_frac50"]+0.01,
           "R06_elastic_main":f["elastic_frac50"]>=f["fixed_frac50"]+0.01,
           "R07_spring_main":f["spring_frac50"]>=f["fixed_frac50"]+0.01,
           "R08_combo_auc_vs_linear":a["combo"]>=a["linear_combo"]+0.005,
           "R09_stiffness_not_critical":f["combo"]>=f["combo_stiff"]-0.005,
           "R10_std_ceiling":f["std_combo"]>=f["std_fixed_opt"]+0.01}
        out[name]={"arms":A,"claims":c}
        print(name,f"{sum(c.values())}/10")
        for kk,v in sorted(A.items(),key=lambda kv:-kv[1]["fidelity"]):
            print(f"  {kk:24s} F={v['fidelity']:.3f} AUC={v['auc']:.3f} t90={v['t90']:.1f}")
        print("  breaks",[k for k,v in c.items() if not v])
    json.dump(out,open(here+"/RESULTS_REPAIR.json","w"),indent=2)
