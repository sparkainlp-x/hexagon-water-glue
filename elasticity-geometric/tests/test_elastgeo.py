# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from elastgeo import run
from serpentine_glue import gate_delta,DEG
def test_gate(): assert gate_delta()==0
def test_hex(): assert int(DEG.max())==6
def test_noop(): 
    a=run([1,2],p0=1.1); b=run([1,2],p0=1.1,pstar=1.1,mode="spring",k=0.8)
    assert abs(a["fidelity"]-b["fidelity"])<1e-9
def test_overshoot_hurts():
    a=run(list(range(10)),p0=0.6,pstar=1.1,mode="spring",k=0.8)
    b=run(list(range(10)),p0=0.6,pstar=2.6,mode="spring",k=0.8)
    assert b["fidelity"]<a["fidelity"]-0.1
def test_bounds():
    r=run([3,4],p0=0.6,pstar=1.1,mode="spring",k=0.8,elastic_w=0.5)
    assert 0<=r["fidelity"]<=1 and 0<=r["auc"]<=1
