<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Hexagon Water Glue

Water between hexagons works like glue: it holds the pieces
together without erasing who each piece is.

## What this is

A classical toy simulation. Three stacked hexagonal sheets
(37 cells each, D6 geometry) of Kuramoto phases, with layer
signs (+, -, +). Neighbour cells do not couple directly:
coupling passes only through interstitial "glue" edges between
hexagons. The glue transforms the coupling lag by a refractive
index knob `n`, the edge direction, the glue thickness, and the
layer sign. "Water" is the label for `n = 1.33`; "gravity-proxy"
is a label for a weak pull toward each cell's home pattern.
These are mathematical knobs, defined exactly in
[PREREG_V7.md](PREREG_V7.md), frozen before the first run.

Honest predecessor line: water *inside* mirrors measured 4/10;
moving the water *between* hexagons doubled it to 8/10.

## Measured results (preregistered, breaks kept)

Score: **8/10 + 8/10** on two paired seed sets (2000-2063 and
fresh-seed audit 3000-3063), equal coupling budget K = 2.4 in
every arm, controls included. Fidelity F, V7 set / audit set:

| Arm | F (V7) | F (audit) |
|---|---|---|
| Water glue, lag transformed | **0.774** | **0.779** |
| Direct coupling, no glue | 0.523 | 0.569 |
| Air glue (n = 1.00) | 0.693 | 0.712 |
| Scrambled glue geometry | 0.689 | 0.689 |
| Lag not transformed | 0.688 | 0.690 |
| Sham glue (random phase) | 0.205 | 0.218 |
| All-plus (+,+,+), no inversion | 0.991 | 0.990 |
| Thick glue (thickness 1.8) | 0.852 | 0.848 |
| Detuned glue (n = 2.00) | 0.863 | 0.856 |
| Pi-trap glue (lag = pi) | 0.084 | 0.086 |

Water glue diversity: **0.825** — it sticks, it does not erase.
Transforming the lag sign with the layer is a real repair:
0.774 vs 0.688 untransformed. The identity+consent gate delta
is exactly 0; the fidelity metric never gates.

Disclosed geometry: the lag constant is set so water
(n = 1.33) makes the glue lag exactly match the home gradient.
"Water glue helps" can only mean "the lag multiplier moves the
coupling toward match", never a free benefit.

## Breaks kept (2 of 10 claims)

- **Water is not the optimum.** Thick glue (0.852) and detuned
  glue at n = 2.00 (0.863) beat water glue (0.774). The best lag
  in this inverted stack sits beyond water match. Claim G6
  (interior optimum at water) broke on both seed sets.
- **Inversion is not recovered.** All-plus (0.991) still crushes
  the (+, -, +) inversion stack (0.774), gap 0.217. Transforming
  the glue lag fixed within-sheet coupling; the inversion cost
  lives between sheets. Claim G7 broke on both seed sets.

No parameter retuning after seeing results. Any next version
needs a new preregistration and fresh seeds.

## Honest limits

Classical toy simulation only. No claim about nature, gravity,
quantum mechanics, brains, consciousness, or living systems.
Zero external replication — that is the bottleneck, stated
plainly. No DOI yet.

## Run it

```bash
python3 run_all.py          # both seed sets, writes RESULTS_V7.json
python3 -m pytest tests/    # 8 tests
```

Requires Python 3 and NumPy. Deterministic: paired seeds,
same result every run.

## Licence

AGPL-3.0-only. Copyright (c) 2026 Jean-Francois Brisson
(Spark AI NLP). See [LICENSE](LICENSE).
