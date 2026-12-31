<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg — elasticity x geometric expansion, 2026-12-31
Frozen before run. Classical toy only; no bee/water/light/elasticity-of-matter/
consciousness claim. Zero external replication. Local, not pushed.
Context: serpentine hexagon-water-glue pushed main f5cd0f9; elastic path
weights dropped, detour routing worth, separation lc0+path1.1 ceiling 0.990.

Model: same hex lattice/detour dynamics as make100 run2, reimplemented with
(a) geometry state p(t)=path lag multiplier, either fixed, linear schedule,
or spring ODE p''=-k(p-p*)-2*zeta*sqrt(k)*p' from contracted p0=0.6;
(b) elastic edge weights w=1+e*cos(diff), per-cell renormalised (equal budget,
fixing run2's unrenormalised elastic); (c) detour fraction f spring variant;
(d) mirror calibrator: p* estimated from 3 noisy views of true optimum.
Metrics: final fidelity, AUC fidelity (mean sampled every 2 time units,
fluidity), steps-to-0.90 (sample index, cap 30).
Regimes: standard (omega sd 0.25, anchor 0.30) and hard (omega sd 0.55,
anchor 0.12) — hard regime preregistered because lc0 ceiling 0.990 leaves
<0.01 headroom in standard regime; elasticity must prove itself where
disturbance exists, not at ceiling.
Seeds fresh disjoint: A 7100-7131, B 7200-7231 paired arms equal budget.
Worth rule: gain >=0.01 vs best fixed/detour arm (final or AUC), both seeds,
else DROP.

Arms (standard unless noted): fixed_contracted p0.6; fixed_opt p1.1 lc0;
fixed_detour p1.5 lc0.6 mix23 (previous best non-ceiling); linear_expand
0.6->1.1/30t lc0; spring k in {0.05,0.2,0.8,3.2} zeta0.15 lc0;
spring_zeta {0.05,0.5,1.0,2.0} k0.8 lc0; spring_overshoot p*=2.6 k0.8;
spring_from_opt p0=1.1 p*=1.1 (no-op control); elastic_w e0.5 fixed_opt;
elastic_w_spring e0.5+k0.8; frac_spring f 0.1->0.7 spring k0.8 p1.1 lc0;
mirror_calib p* = 1.1+mean(3 N(0,0.15)) spring k0.8; mirror_blind p*=1.4;
resonance_forced p*=1.1+0.3 sin(2pi t/7) spring k0.8 (period~7.0 = 2pi/sqrt(k));
off_resonance period 2.3; hard variants: hard_fixed_opt, hard_linear,
hard_spring k0.8 z0.15, hard_spring_soft k0.05, hard_elastic_w,
hard_combo spring+elastic_w+mix23, hard_fixed_detour.
Gate/anchor/specialist checks: gate delta analytic; anchor_off spring;
generalist_eval spring.

Claims (20): E01 spring_best>=fixed_contracted+0.03 final;
E02 spring_best>=fixed_opt+0.01 final (worth vs best fixed);
E03 spring_best AUC>=fixed_opt AUC+0.01 (fluidity worth);
E04 spring_best AUC>=linear AUC+0.01;
E05 interior stiffness: best k not in {0.05,3.2};
E06 interior damping: best zeta in {0.15,0.5,1.0} and >=zeta2.0+0.005 AUC;
E07 overshoot target drops final >=0.03 vs spring k0.8;
E08 spring_from_opt within 0.005 of fixed_opt (no-op control);
E09 elastic_w>=fixed_opt+0.01 final;
E10 elastic_w_spring>=spring k0.8+0.01 AUC (interaction);
E11 frac_spring>=fixed_opt+0.01 AUC;
E12 mirror_calib>=mirror_blind+0.01 final;
E13 resonance>=off_resonance+0.01 AUC;
E14 hard_spring>=hard_fixed_opt+0.01 final;
E15 hard_spring AUC>=hard_linear AUC+0.01;
E16 hard_combo>=hard_fixed_detour+0.01 final;
E17 hard_elastic_w>=hard_fixed_opt+0.01 final;
E18 anchor: spring>=anchor_off+0.02 final;
E19 specialist: spring>=generalist_eval+0.10;
E20 gate delta==0 and diversity spring>=0.5.
Breaks kept. Repair prereg separate fresh seeds if breaks.
