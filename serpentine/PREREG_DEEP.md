<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Deep prereg — detour routing (frozen before deep run)
Repair found detour2 (half budget 2-step detour) 0.890/0.892 vs thick 0.861/0.862.
Deep asks: is it routing geometry or just longer-range averaging?
Fresh seeds E 4500-4531, F 4600-4631. Same dynamics/budget.
Arms: thick control; detour frac {0.25,0.5,0.75,1.0} of glue budget to 2-step;
detour_scrambled (2-step edges rewired random pairs, lag dx shuffled, frac .5);
detour_path26 (frac .5, path 2.6 overshoot); detour_anchor_off; detour_allplus.
Claims D1-D8 both sets:
D1 detour.5 >= thick+0.02 (replicate)
D2 detour.5 >= scrambled+0.02 (geometry specific)
D3 interior frac: detour.5 >= detour.25 and >= detour1.0 -0.01 (not all-detour)
D4 detour_path26 <= detour.5 -0.02 (overshoot drops)
D5 anchor on >= anchor off +0.05
D6 allplus >= detour.5 -0.02 (inversion cost persists)
D7 diversity detour.5 >=0.50
D8 gate delta exactly 0
Worth rule: insert detour routing into hexagon-water-glue next version only
if D1+D2 pass both sets; else drop.
