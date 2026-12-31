<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Summary — serpentine in hexagon water glue, 2026-12-31
Classical toy; labels are knobs; no bee/water/light/
consciousness claim. Zero external replication.
Preregs frozen before runs: base 0058dff01e05, repair 011475fe345a, deep 31998314991c.
Fresh disjoint seeds A/B 4100s/4200s, C/D 4300s/4400s, E/F 4500s/4600s, paired arms, equal budget.

## Scores
Base 16/20 + 18/20. Repair 3/6 + 3/6. Deep 7/8 + 7/8. Tests 5/5.

## Ranking (fidelity, A/B then C-F ranges)
1. Detour routing frac .75: 0.894/0.897 — best
2. Detour frac .50: 0.889-0.892 (repair+deep, 4 seed sets)
3. Detour frac .25: 0.878/0.881; detour 1.0: 0.865/0.873
4. Serpentine path1.5 rigid = thick-equivalent: 0.862/0.858 (identical lag)
5. Serpentine elastic e=+.5: 0.858/0.857 (elasticity slightly hurts here)
6. Straight water: 0.798-0.811; air straight 0.699/0.709
7. Overshoot path2.6: 0.804/0.808 rigid; detour overshoot path2.6: 0.686/0.695
8. Contracted path0.6: 0.630/0.638; sham 0.211/0.220; pi-trap 0.081/0.083
All-plus still crushes inversion: detour allplus 0.956/0.957 vs (+,-,+) 0.889/0.892.

## Laws / verdict
- Path-length serpentine alone is NOT a new mechanism: gain +0.05/+0.06 over
  straight is exactly thick/detuned lag (known V7 break), interior optimum path1.5.
  Elastic adaptive weights: no gain (-0.004/-0.001). Alt-bend, distributed lag,
  elastic-negative: no gain vs thick. DROP those.
- Serpentine DETOUR ROUTING is worth it: half budget routed via 2-step detour
  cells beats thick-equivalent +0.028..+0.031 on 4 fresh seed sets, and beats
  scrambled detour geometry by ~0.19 (geometry specific, not averaging).
  Interior fraction optimum near 0.75; all-detour worse; overshoot path breaks it.
- Detour nearly replaces anchor: anchor-off detour 0.885/0.889 vs anchor-on
  0.889/0.892 (D5 break kept — anchor insurance law weakens when routing is good).
- Gate delta exactly 0; diversity 0.80-0.83 (sticks, not erase); mirror RMSE
  1/2/3-way 0.297/0.212/0.173; interior hex degree 6; specialist >> generalist eval.
- Wave proxy: wave1.4 > wave0.7 on B only (S07 break A) — lag-scale direction weak.
Next falsifiable: insert detour routing frac~0.5-0.75 into hexagon-water-glue
next version (new prereg), test 3-step detour + detour in honeycomb-avatar;
external replication. Worth: YES detour routing only. Drop: path/elastic/bend.
