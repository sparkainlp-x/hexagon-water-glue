# Preregistration V7 — water glue between hexagons (frozen before any V7 run)

Date frozen: 2026-12-28, before the first execution of v7_water_glue.py.
Origin: Jean, Dec 28 17:48 EST: "V7. Transforne water between
hexagons fo glue" — transform water between hexagons for glue.
V1 (PREREG.md) put water *inside* the mirror and measured 4/10 +
4/10: water slightly worse than air (0.674 vs 0.692), and the
inversion was incomplete because the neighbour lag sign was not
flipped with the layer. V7 moves the water: not inside the mirror,
but *between* hex cells, as an interstitial glue that transforms
the coupling between neighbours. V1 results stay untouched.

## Honest frame

Classical toy simulation only. "Water", "glue", "hexagon",
"gravity-proxy", "inversion" are labels for mathematical knobs
defined below. No claim about nature, gravity, quantum mechanics,
brains, consciousness, or living systems. Zero external
replication. Breaks are kept; bars below do not move after the run.

## Model (frozen)

- 3 stacked sheets (layers), signs s = (+1,-1,+1) in the inversion
  arms, (+1,+1,+1) in the all-plus control. Each sheet is a
  hexagonal patch (axial coordinates, radius 3, 37 cells, each cell
  up to 6 neighbours — D6 geometry).
- Home identity pattern per cell: phi = (pi/6) * x, x = q + r/2
  (axial to cartesian). Target per layer: theta = s_l * phi.
  Neighbour home differences are (pi/6)*dx, dx in {+-1, +-1/2}.
- Kuramoto phases, Euler dt=0.05, T=60. omega ~ N(0, 0.25),
  initial phases uniform. Paired seeds: same omega/init every arm.
- Coupling ONLY through interstitial glue edges between neighbour
  cells (no direct cell-cell term except the direct control):
  term (K_glue/deg_i) * sum_j sin(theta_j - theta_i - alpha_ij),
  alpha_ij = s_l * n * beta * dx_ij * thickness, with
  beta = (pi/6)/1.33, so water (n=1.33, thickness=1) makes the
  glue lag exactly match the home gradient. Disclosed geometry:
  "water glue helps" can only mean "the lag multiplier moves the
  coupling toward match", never a free benefit. Air glue n=1.00
  undermatches; detuned glue n=2.00 overshoots.
  - transformed lag: alpha carries the layer sign s_l (the V1
    break repaired as a new experiment). Untransformed control:
    alpha without s_l, everything else identical.
- Interlayer coupling same cell, adjacent layers: K_lay total,
  term (s_l*s_l') * sin(theta' - theta), split over layer
  neighbours. Gravity-proxy pull (label only): g=0.30 toward
  s_l*phi. Budget per cell frozen: K_glue=1.8, K_lay=0.6,
  K_tot=2.4 in EVERY arm, controls included (equal budget).
- Controls, same budget: direct coupling (alpha=0, no glue
  transform), air glue (n=1), scrambled glue geometry (edges
  rewired to random cell pairs, same edge count, lag dx values
  shuffled, fixed seed 777), sham glue (alpha uniform random
  phase per directed edge, fixed seed 999), all-plus no-inversion,
  thin glue (thickness 0.5), thick glue (thickness 1.8), detuned
  glue (n=2.00), pi-trap glue (alpha forced to pi on every edge)
  and pi+0.10 offset.
- Identity+consent gate (readout rule, separate from dynamics):
  accept iff fingerprint match AND consent; the fidelity metric
  never gates. Gate delta = accepted forged/no-consent readouts
  over a metric sweep; preregistered exactly 0.
- Metrics at T: fidelity F = mean over layers of
  |mean_cells exp(i*(theta - s_l*phi))|; diversity = phase entropy
  of all 111 phases in 12 bins, / ln(12).
- Seed sets: V7 seeds 2000-2063; fresh-seed audit 3000-3063.
  A claim passes only if it holds on BOTH sets. Means over seeds.

## Claims (frozen bars)

- G1 (glue beats direct): F(water glue) >= F(direct) + 0.03.
- G2 (water glue beats air glue): F(water) >= F(air) + 0.03.
- G3 (glue geometry specific): F(water) >= F(scrambled) + 0.03.
- G4 (transformed lag, the V1 break): F(transformed) >=
  F(untransformed) + 0.03.
- G5 (glue sticks, does not erase): F(water) >= 0.70 AND
  diversity(water) >= 0.50.
- G6 (interior optimum): F(medium) >= F(thin)+0.02 AND
  >= F(thick)+0.02 AND >= F(detuned n=2)+0.02.
- G7 (inversion recovery): |F(water glue, +,-,+) -
  F(water glue, all-plus)| <= 0.05 — flipping the lag sign with
  the layer restores flip invariance that V1 broke (gap was 0.116).
- G8 (pi-trap in glue): F(alpha=pi) <= 0.35 AND the +0.10 offset
  does NOT rescue by >= 0.05 (V1 law carried into glue).
- G9 (sham glue destroys): F(water) >= F(random-phase sham) + 0.10.
- G10 (gate delta exactly 0): forged or no-consent readouts are
  accepted 0 times across the metric sweep; metric never gates.

## Kill conditions

- If G1/G2 break on either set: water between hexagons gives
  nothing in this toy at these parameters; publish the null.
- If G4 breaks: transforming the lag sign is not the V1 repair.
- If G5 breaks: glue fidelity is bought by erasure; say so.
- No parameter retuning after seeing results. Any next version needs a new
  preregistration and fresh seeds.
