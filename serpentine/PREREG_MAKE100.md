<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg make-100 — serpentine detour, all previous ideas (frozen before run)
Classical toy only. No bee/water/light/consciousness/brain claim. Local, no push.
Fresh seeds G=5100-5131, H=5200-5231, paired arms, equal budget (fractions sum 1,
anchor/K totals renormalised where stated). Training seeds 5000-5015 only for
learned fraction / learned spacing selection. Bars frozen below; FAILs kept.

Arms: detour50 (2-step frac .5 baseline), detour75, detour3_50 (3-step),
mix23 (frac .35 2-step + .35 3-step), learned_frac (train-selected),
adaptive_frac (online neighbour-disagreement), gated_detour (same-house detour
edges only, renormalised), ungated_detour=detour50, tailored_frac (per-cell frac
by |omega| need, mean .5), shuffled_need control, specialist_frac (layer fracs
.75/.5/.75) vs uniform667, generalist (all-plus eval inverted), mirror_blind
(alpha offset +0.30 uncorrected) vs mirror_learned (3-view estimate subtracted),
anchor_rigid vs anchor_adaptive (home shifts +0.8 at t=30, adaptive follows with
consent), frame_anchor (boundary-only, equal total) vs all_anchor,
vargeo_schedule (path .6->1.5) vs fixed15 vs overshoot schedule .6->2.6,
spaced_scales (train-selected lag scales) vs uniform_scales (.8/1/1.2),
silence_reset (coupling pauses, K boosted equal budget) vs continuous,
elastic_resonance (K modulated at f0) vs off_resonance, kai_periodic
(frac oscillates period 24) vs kai_wrong (period 7) vs const mean,
cern_gated (layer coupling gated+anchor) vs cern_ungated (strong ungated),
n_sweep refraction proxy n=1.0/1.33/1.5/2.0 at path1.5,
combo_all (detour.65+gated+tailored+mirror-learned+frame anchor) vs detour50.
Analytic: base-rate PPV, calibration 1/2/3-way, fragment strided vs contiguous,
Byzantine median vs mean, order permutation invariance, gate delta.

Claims (each seed set separately):
M01 detour3_50 >= detour50+0.01
M02 mix23 >= detour50+0.01
M03 learned_frac >= detour50+0.01
M04 adaptive_frac >= detour50+0.01
M05 gated_detour >= ungated+0.01
M06 tailored_frac >= detour50+0.01 and > shuffled_need
M07 specialist_frac >= uniform667+0.01
M08 specialist >> generalist_eval +0.10
M09 mirror_learned >= mirror_blind+0.03
M10 anchor_adaptive >= anchor_rigid+0.03 (shifted home)
M11 frame_anchor >= all_anchor+0.01
M12 vargeo_schedule >= fixed15+0.01
M13 overshoot_schedule <= vargeo_schedule-0.02
M14 spaced_scales >= uniform_scales+0.01
M15 silence_reset >= continuous(detour50)+0.01
M16 elastic_resonance >= off_resonance+0.01
M17 kai_periodic >= const+0.01 and >= kai_wrong
M18 cern_gated >= cern_ungated+0.02
M19 refraction interior: best n in {1.33,1.5} and >= n=1.0+0.02
M20 combo_all >= detour50+0.02
Analytic checks reported separately (not in /20): PPV rare<0.15<common,
calibration 3<2<1, strided>contiguous, median>mean under Byzantine,
order delta <1e-9, gate delta 0, hex degree 6.
