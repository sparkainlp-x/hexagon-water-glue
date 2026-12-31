<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Repair prereg — elasticity x geometry factorial, 2026-12-31
Frozen before run. Base A/B 6/20+6/20 breaks kept (E01-E06,E09-E11,E13-E15,
E17,E18). Signal to decompose: hard_combo (spring+elastic_w+mix23) F
0.933/0.929 vs hard_fixed_opt 0.915/0.909 (+0.018/+0.020), while hard_spring
alone +~0.000 and hard_elastic_w negative. Is it elasticity, mix23, or the
interaction? Fresh seeds C 7300-7331, D 7400-7431, paired, hard regime
(noise 0.55 anchor 0.12 lc0 p*=1.1) unless noted. Classical toy, local.
Arms factorial 2x2x2: geometry {fixed p1.1, spring 0.6->1.1 k0.8 z0.15} x
elastic_w {0,0.5} x routing {frac2=0.5, mix23 0.35/0.35}; plus linear+elastic
+mix23; spring stiff k3.2 combo; spring soft k0.05 combo; standard-regime
combo vs fixed_opt (ceiling check).
Claims: R01 combo>=best single-factor arm+0.01 final both seeds (true
interaction); R02 combo>=fixed_mix23+0.01; R03 combo>=elastic_mix23_fixed
+0.01 (spring contributes); R04 combo>=spring_mix23+0.01 (elastic_w
contributes); R05 mix23 main effect: fixed_mix23>=fixed_frac50+0.01;
R06 elastic main effect fixed: elastic_frac50>=fixed_frac50+0.01;
R07 spring main effect: spring_frac50>=fixed_frac50+0.01;
R08 combo AUC>=linear_combo AUC+0.005; R09 combo>=stiff combo-0.005
(stiffness not critical); R10 standard combo>=standard fixed_opt+0.01.
Worth rule unchanged >=0.01 both seeds vs best fixed/detour.
