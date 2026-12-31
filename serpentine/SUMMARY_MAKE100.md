<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Make-100 summary — serpentine detour x all previous ideas, 2026-12-31
Classical toy; no bee/water/light/consciousness claim.
Zero external replication. Preregs frozen before each run: make100 0aa7baa51f1d,
repair 3b5ede13768f, deep2 029af1112e9a. Fresh disjoint seeds G/H 5100s/5200s,
I/J 5300s/5400s, K/L 5500s/5600s, paired arms, equal budget. Tests 5/5.
Scores: make100 6/20+6/20 (bars +0.01 strict, breaks kept), repair 8/12+8/12,
deep2 ablation 7/8+7/8.

## Ranking (fidelity)
1. lc0+path1.1 (no layer coupling, lag product n*path~1.46): 0.990/0.989
2. combo_lc0 (mix23+lc0+path1.1): 0.990/0.990 (mix adds ~0 at ceiling)
3. combo (mix23+lc0.3+path1.1): 0.975/0.975; combo_nomix 0.964; combo_nolc 0.949/0.950; combo_nopath 0.925
4. lc0 alone 0.953/0.954; lc0.15 0.938; lc0.3 (cern_gated) 0.922-0.925
5. path1.1 alone 0.924/0.915; n=1.0,path1.5 0.921/0.916 = n=1.33,path1.128 exactly (product equivalence)
6. mix23 0.900-0.902 (replicates, +0.010 vs detour50); detour3_50 0.899; detour75/learned 0.896/0.897
7. detour50 baseline 0.889-0.892; adaptive/kai/vargeo/spaced/tailored/shuffled/specialist-frac all 0.891-0.895 (no gain)
8. frame_anchor 0.884/0.885; bent_ungated 0.872-0.874; silence 0.732-0.734; overshoot schedule 0.690-0.692; generalist_eval 0.647-0.650

## Worth / drop
- WORTH (biggest): specialist separation — layer coupling hurts monotonically
  (lc0.6 detour50 0.892 -> lc0.3 0.924 -> lc0 0.953 -> lc0+path1.1 0.990).
  Ungated cross-layer coupling is the homogenizer here (cern_ungated 0.759-0.761).
- WORTH: lag-product optimum n*path ~1.46 (path1.1 at n=1.33); refraction
  label is not specific — n and path are interchangeable (exact equivalence).
- WORTH (small): mix23 detour (2-step+3-step) +0.010 replicated 4 seed sets;
  detour3 alone +0.007; learned frac 0.75 +0.004-0.005 (below +0.01 bar, kept).
- WORTH: mirror-learned offset (0.892 vs blind 0.828-0.848); anchor-adaptive
  phase fidelity 0.916-0.920 vs rigid 0.618-0.620 (magnitude metric was
  shift-invariant — flaw found and repaired with phase fidelity).
- DROP: identity-gated detour as defined (3-colouring => 0 same-house 2-step
  or bent-intermediate edges, budget lost, combo_all collapsed 0.518-0.527);
  proper consent-gated subset renormalised only +0.002-0.003 (T06 break).
  Bent detour, tailored/shuffled need, specialist layer fracs, adaptive frac,
  kai periodic, vargeo schedule, phonetic/music spacing scales, silence reset,
  elastic resonance (off-resonance 2.7 best modulation +0.002, R08 break),
  frame-only anchor. All no gain vs detour50 at equal budget.
- Analytic: PPV rare 0.083 vs common 0.826 (base rate dominates); calibration
  RMSE 0.297/0.212/0.173 (3<2<1); fragment strided 0.642 > contiguous 0.638
  (200 draws, tiny); Byzantine median err 0.042 << mean 0.429; order delta 0;
  gate delta 0; hex degree 6.
Next falsifiable: insert lc-separation + path1.1 + mix23 into hexagon-water-glue
next version (new prereg, Jean's word to push); test lc0 in honeycomb-avatar and
specialist-federation; external replication. Ceiling 0.990 is toy-internal.
