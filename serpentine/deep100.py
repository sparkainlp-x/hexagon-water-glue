# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Make-100 deep2 ablation. See PREREG_MAKE100_DEEP2.md. Classical toy only."""
import hashlib,json,os
from make100 import run2
def arms(seeds):
    return {"detour50":run2(seeds,frac2=0.5),
     "combo":run2(seeds,frac2=0.35,frac3=0.35,layer_couple=0.3,path=1.1),
     "combo_lc0":run2(seeds,frac2=0.35,frac3=0.35,layer_couple=0.0,path=1.1),
     "combo_nomix":run2(seeds,frac2=0.5,layer_couple=0.3,path=1.1),
     "combo_nopath":run2(seeds,frac2=0.35,frac3=0.35,layer_couple=0.3,path=1.5),
     "combo_nolc":run2(seeds,frac2=0.35,frac3=0.35,layer_couple=0.6,path=1.1),
     "consent_gated":run2(seeds,frac2=0.5,consent_gate=True),
     "lc0_path11":run2(seeds,frac2=0.5,layer_couple=0.0,path=1.1)}
if __name__=="__main__":
    here=os.path.dirname(os.path.abspath(__file__))
    print("deep2 prereg sha256",hashlib.sha256(open(here+"/PREREG_MAKE100_DEEP2.md","rb").read()).hexdigest()[:12])
    out={}
    for name,seeds in [("K",list(range(5500,5532))),("L",list(range(5600,5632)))]:
        A=arms(seeds); f={k:v["fidelity"] for k,v in A.items()}
        c={"T01_combo_synergy":f["combo"]>=f["detour50"]+0.05,
           "T02_combo_lc0":f["combo_lc0"]>=f["combo"]+0.005,
           "T03_mix_contributes":f["combo"]>=f["combo_nomix"]+0.005,
           "T04_path_contributes":f["combo"]>=f["combo_nopath"]+0.005,
           "T05_lc_contributes":f["combo"]>=f["combo_nolc"]+0.005,
           "T06_consent_gated":f["consent_gated"]>=f["detour50"]+0.01,
           "T07_lc0_path11":f["lc0_path11"]>=f["detour50"]+0.03,
           "T08_diversity":A["combo"]["diversity"]>=0.50}
        out[name]={"arms":A,"claims":c}
        print(name,f"{sum(c.values())}/8",{k:round(v,3) for k,v in sorted(f.items(),key=lambda kv:-kv[1])},
              "div_combo",round(A["combo"]["diversity"],3),"breaks",[k for k,v in c.items() if not v])
    json.dump(out,open(here+"/RESULTS_MAKE100_DEEP2.json","w"),indent=2)
