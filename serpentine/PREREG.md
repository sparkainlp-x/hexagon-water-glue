<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration — serpentine in hexagon water glue (frozen before run)
Date: 2026-12-31. Jean: "Check serpentine possible in lights water bee hexagons glue repo"
Classical toy only. Labels (light/water/bee/serpentine/glue) are mathematical
knobs. No claim about bees, water, light, nature, consciousness. Zero external
replication. Breaks kept, bars unmoved.

## Model (extends hexagon-water-glue V7, main 391e83b, 8/10+8/10)
3 sheets signs (+,-,+), hex radius 3 (37 cells, interior degree 6), home
phi=(pi/6)x, Kuramoto dt=.05 T=60, omega N(0,.25), paired seeds,
K_glue=1.8 K_lay=0.6 equal budget every arm, anchor pull g=0.30 unless off.
Glue lag alpha = s_l * n * beta * dx * thickness * path * wave,
beta=(pi/6)/1.33, n=1.33 water label.
- path = serpentine arc-length / straight distance (detour lengthens lag).
  Straight path=1. Serpentine path in {0.6 contracted,1.25,1.5,1.8,2.2,2.6 overshoot}.
- wave = wavelength/refraction proxy lag scale {0.7,1.0,1.4} (shorter wave -> larger scale, by definition disclosed).
- elastic coupling: edge weight w=1+e*cos(theta_j-theta_i-alpha), e=0.5,
  renormalised per cell by mean w (equal budget). Rigid e=0.
- thick-equivalent control: straight, thickness=1.5, same lag as path=1.5.
  Serpentine-specific gain = serpentine_elastic minus thick-equivalent.
- mirror calibration: lag-offset estimate RMSE from 1/2/3 noisy views sigma=0.3.
- gate: identity AND consent, metric never gates, delta exactly 0.
Seeds fresh disjoint A 4100-4131, B 4200-4231 (32 each, paired arms).
Claim passes only if holds on BOTH sets (means).

## Claims (20)
S01 serpentine path1.5 >= straight water +0.03
S02 serpentine elastic >= path-only rigid +0.02
S03 serpentine elastic >= thick-equivalent +0.02 (serpentine-specific, worth test)
S04 overshoot path2.6 <= path1.5 -0.03
S05 contracted path0.6 <= straight -0.02
S06 interior optimum: best path in sweep is interior (not 0.6 nor 2.6) and >= straight+0.03
S07 wave1.4 >= wave0.7 +0.03 (lag scale direction)
S08 wave interior/overshoot check: wave1.4 at path1.5 <= path1.5 wave1.0 +0.02 (combined overshoot no extra gain)
S09 anchor on >= anchor off +0.05 (serpentine elastic)
S10 diversity serpentine elastic >=0.50 (sticks, not erase)
S11 fidelity serpentine elastic >=0.80
S12 all-plus >= serpentine elastic (+,-,+) -0.02 (inversion cost persists check)
S13 mirror RMSE 3way < 2way < 1way
S14 gate delta exactly 0
S15 interior hex degree == 6 (bee-hex geometry check)
S16 pi-trap alpha=pi fidelity <=0.35
S17 sham random lag <= serpentine elastic -0.10
S18 elastic gain at overshoot path2.6 < elastic gain at path1.5 (elasticity cannot rescue overshoot fully)
S19 specialist signs fidelity to own homes >= generalist all-plus evaluated on (+,-,+) homes +0.10
S20 serpentine elastic >= air glue n=1 straight +0.05
Kill: if S03 breaks, serpentine-specific gain not worth separate mechanism
(drop / keep only as lag-length knob = thick glue already known).
