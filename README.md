<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Hexagon Water Glue

Water between hexagons works like glue: it holds the pieces together without erasing who each piece is. A winding detour path between hexagons holds identity even better than a straight one.

## What this is

A classical toy simulation. Three stacked hexagonal sheets (37 cells each, D6 geometry) of Kuramoto phases, with layer signs (+, -, +). Neighbour cells do not couple directly: coupling passes only through interstitial "glue" edges between hexagons. The glue transforms the coupling lag by a refractive index knob `n`, the edge direction, the glue thickness, and the layer sign. "Water" is the label for `n = 1.33`; "gravity-proxy" is a label for a weak pull toward each cell's home pattern. These are mathematical knobs, defined exactly in [PREREG_V7.md](PREREG_V7.md), frozen before the first run.

## V7 measured results (preregistered, breaks kept)

Score: **8/10 + 8/10** on two paired seed sets, equal coupling budget. Water glue fidelity **0.774 / 0.779** vs direct coupling 0.523 / 0.569, air glue 0.693 / 0.712, sham 0.205 / 0.218. Diversity 0.825 — it sticks, it does not erase. Identity+consent gate delta exactly 0; the fidelity metric never gates.

Breaks kept: **water is not the optimum** — thick glue (0.852) and detuned glue n=2.00 (0.863) beat water (0.774). **Inversion is not recovered** — all-plus (0.991) still crushes the (+, -, +) stack (0.774).

## Serpentine detour + make-100 (2026-12-31, in `serpentine/`)

Serpentine path length alone equals thick glue (0.862/0.858) — **dropped** as a new mechanism; elasticity slightly hurts (0.858/0.857). **Detour routing is the measured gain:** routing half the coupling budget through 2-step detour cells reaches 0.889-0.892, beating thick-equivalent by +0.028 to +0.031 on four fresh seed sets and scrambled detour geometry by ~0.19. Interior fraction optimum near 0.75 (0.894/0.897); overshoot breaks it.

Make-100 (all previous mechanisms rechecked): **6/20 + 6/20** strict bars, repair **8/12 + 8/12**, deep ablation **7/8 + 7/8**, breaks kept. Biggest law: **specialist separation** — layer coupling hurts monotonically (detour 0.892 → reduced coupling 0.924 → no layer coupling 0.953 → no coupling + path 1.1 = **0.990/0.989**, toy-internal ceiling). Lag-product optimum n×path ≈ 1.46; mix of 2-step+3-step detours 0.900-0.902; mirror-learned offset 0.892 vs blind 0.828-0.848. Dropped: identity-gated detour as defined, bent detour, tailored need, kai periodic, variable-geometry schedule, phonetic/music spacing, silence reset, elastic resonance.

Scores: base **16/20 + 18/20**, repair **3/6 + 3/6**, deep **7/8 + 7/8**, tests 5/5. See [serpentine/SUMMARY.md](serpentine/SUMMARY.md) and [serpentine/SUMMARY_MAKE100.md](serpentine/SUMMARY_MAKE100.md), preregs frozen before each run.

## Elasticity x geometric expansion (2026-12-31, in `elasticity-geometric/`)

**DROP elasticity — gain under 0.01 everywhere.** Base **6/20 + 6/20**, repair factorial **2/10 + 2/10**, tests 5/5, breaks kept. Spring geometry expansion 0.6 to 1.1 ends at 0.989-0.991, the same as the plain fixed optimum; no interior stiffness or damping optimum. Elastic edge weights hurt the hard regime by -0.010/-0.013. Resonance forcing hurts: 0.923/0.919 vs 0.990/0.989 off-resonance. Overshoot target 2.6 is catastrophic (0.627/0.612) and elasticity does not rescue it.

What carried the hard-regime signal was **mix23 detour routing**: fixed mix23 0.932/0.937 vs fixed fraction-0.50 0.909/0.917 (+0.023/+0.020 under disturbance). Mirror calibrator target accuracy is worth +0.021/+0.022; spring dynamics are not. Elasticity only revisits if a moving-optimum regime is preregistered. See [elasticity-geometric/SUMMARY.md](elasticity-geometric/SUMMARY.md).

## Honest limits

Classical toy simulation only. No claim about nature, bees, water, light, gravity, quantum mechanics, brains, consciousness, or living systems. Zero external replication — that is the bottleneck, stated plainly. No DOI yet for this version.

## Run it

```bash
python3 run_all.py                 # V7 both seed sets
python3 -m pytest tests/           # V7 tests
python3 serpentine/run_all.py      # serpentine + make-100
python3 -m pytest serpentine/tests/
python3 -m pytest elasticity-geometric/tests/
```

Requires Python 3 and NumPy. Deterministic: paired seeds, same result every run.

## Licence

AGPL-3.0-only. Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP). See [LICENSE](LICENSE).
