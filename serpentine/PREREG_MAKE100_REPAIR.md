<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg make-100 repair (frozen before repair run; make100 breaks kept)
Diagnosis from G/H: identity-gate as defined had 0 same-house 2-step edges
(budget lost, combo collapse); fidelity magnitude is invariant to constant
home shift (anchor test flawed); weaker layer coupling and lower n*path
product won. Repair mechanisms, fresh seeds I=5300-5331, J=5400-5431:
bent detour i->m->j gated by intermediate identity (HOUSE[m]==HOUSE[i]) vs
bent ungated vs straight detour50; layer_couple 0 / 0.15 / 0.3;
path sweep at n=1.33 (0.9/1.1/1.3/1.5) + equivalence n=1,path1.5 vs
n=1.33,path1.128; phase-sensitive fidelity for anchor rigid vs adaptive;
K-modulation freq sweep 0.5/1.0/2.7/5.0 (no elastic weight);
mix23 replication; combo_fixed = mix23(frac2.35+frac3.35)+layer_couple0.3
+path1.1+mirror-learned(offset.3) vs detour50 and vs mix23 alone;
fragment analytic many-draw mean strided vs contiguous.
Claims:
R01 bent_gated >= detour50+0.01
R02 bent_ungated >= detour50+0.01
R03 bent_gated >= bent_ungated+0.005
R04 layer_couple0 >= detour50+0.02
R05 best path in {0.9,1.1,1.3} >= path1.5+0.01
R06 equivalence |n1p1.5 - n1.33p1.128| < 0.005
R07 phase anchor_adaptive >= anchor_rigid+0.03 (phase fidelity)
R08 best modulation freq >= detour50+0.01
R09 mix23 >= detour50+0.005 (replicate)
R10 combo_fixed >= detour50+0.02
R11 combo_fixed >= mix23+0.01
R12 fragment strided mean > contiguous mean (200 draws)
