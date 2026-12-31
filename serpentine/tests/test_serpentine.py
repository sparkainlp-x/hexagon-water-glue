# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from serpentine_glue import run, gate_delta, mirror_rmse, DEG, N
def test_cells(): assert N==37 and DEG.max()==6
def test_gate(): assert gate_delta()==0
def test_mirror(): assert mirror_rmse(3)<mirror_rmse(2)<mirror_rmse(1)
def test_deterministic():
    a=run([4100,4101],path=1.5,elastic=0.5); b=run([4100,4101],path=1.5,elastic=0.5)
    assert a==b and 0<=a["fidelity"]<=1
def test_serp_runs(): assert run([4100],path=2.6)["fidelity"]>=0
