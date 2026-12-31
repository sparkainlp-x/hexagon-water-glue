<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Prereg make-100 deep2 ablation (frozen before run; prior breaks kept)
Fresh seeds K=5500-5531, L=5600-5631. Ablate combo_fixed synergy and test
proper consent-gated detour (random 50% detour edges, degree renormalised
to selected subset, budget preserved) vs ungated detour50.
Arms: detour50, combo (mix23+lc0.3+path1.1), combo_lc0, combo_nomix
(detour50+lc0.3+path1.1), combo_nopath (mix23+lc0.3+path1.5),
combo_nolc (mix23+lc0.6+path1.1), consent_gated_detour, lc0_path11,
lc0_mix23_path11 (=combo_lc0 duplicate check omitted).
Claims:
T01 combo >= detour50+0.05 (replicate synergy)
T02 combo_lc0 >= combo+0.005
T03 combo >= combo_nomix+0.005 (mix contributes)
T04 combo >= combo_nopath+0.005 (path contributes)
T05 combo >= combo_nolc+0.005 (lc reduction contributes)
T06 consent_gated >= detour50+0.01
T07 lc0_path11 >= detour50+0.03
T08 combo diversity >=0.50
