<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Elasticity x geometric expansion — summary, 2026-12-31
In hexagon-water-glue, elasticity-geometric/. Classical toy; no bee/water/light/material-elasticity/
consciousness claim. Zero external replication. Preregs frozen before runs:
base 1f7a5a6ced68, repair a845c9dc78c4. Fresh disjoint seeds A/B 7100s/7200s,
C/D 7300s/7400s, paired, equal budget. Tests 5/5.
Scores: base 6/20+6/20, repair factorial 2/10+2/10. Breaks kept.

## Verdict: DROP elasticity (gain <0.01 everywhere)
- Spring geometry expansion 0.6->1.1 (k 0.05-3.2, zeta 0.05-2.0): final
  0.989-0.991 = fixed_opt 0.989/0.990, AUC diff <=0.003. No interior
  stiffness/damping optimum (best k=3.2 boundary, zeta flat) — geometry
  path barely matters once lc0 separation holds; contracted fixed still
  0.966/0.968, so expansion gain over contracted is only +0.023, and a
  plain fixed optimum captures all of it.
- Elastic edge weights (renormalised): neutral standard (0.989/0.990),
  HURTS hard regime: elastic_frac50 0.899/0.904 vs fixed 0.909/0.917
  (-0.010/-0.013). Interaction spring+elastic: no gain (R03/R04 breaks).
- Resonance forcing hurts: 0.923/0.919 vs off-resonance 0.990/0.989.
  Frac-spring neutral. Linear expansion AUC -0.002/-0.004 vs spring
  (below bar). Hard spring = hard fixed (+0.000/+0.001).
- Overshoot target p*=2.6 catastrophic 0.627/0.612 (geometry optimum is
  real; elasticity does not rescue overshoot). No-op control exact.
- Anchor-off 0.982/0.980 at lc0 (anchor insurance small at ceiling);
  specialist >> generalist_eval 0.689/0.691; gate delta 0.

## What actually carried the hard-regime signal: mix23 routing
Base hard_combo +0.018/+0.020 vs hard_fixed_opt decomposed in repair:
fixed_mix23 0.932/0.937 vs fixed_frac50 0.909/0.917 = +0.023/+0.020
(R05 pass both). Spring and elastic_w add ~0 / negative on top of mix23.
So detour mix23 worth grows under disturbance; elasticity adds nothing.
Mirror calibrator: calib p*=0.999 F 0.991/0.990 vs blind p*=1.4
0.970/0.968 (+0.021/+0.022, E12 pass) — target accuracy matters,
spring dynamics do not.

Next falsifiable: mix23+lc0+path1.1 under harder disturbance / real
labelled data; elasticity only revisit if a regime with moving optimum
p*(t) drift is preregistered (spring tracking vs fixed). External replication.
