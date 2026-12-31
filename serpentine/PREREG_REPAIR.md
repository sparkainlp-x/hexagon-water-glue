<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Repair prereg — serpentine-specific mechanisms (frozen before repair run)
Base result: path1.5 rigid = thick-equivalent exactly (same lag), elastic e=+.5
slightly hurt. Repair asks if ANY serpentine-specific mechanism beats the
thick-equivalent control. Fresh seeds C 4300-4331, D 4400-4431. Same dynamics/budget.
Arms: thick_equiv (control), alt_bend (alpha=base*1.5 + (-1)^edge*0.15),
distributed (mean sin over sublag scales 0.8/1.0/1.2 of base*1.5),
elastic_neg (e=-0.5, path1.5), detour2 (half budget neighbour glue path1.5,
half budget 2-step detour cells lag=2*base*1.5 along same direction).
Claims R1-R6, both sets:
R1 alt_bend >= thick+0.02; R2 distributed >= thick+0.02; R3 elastic_neg >= thick+0.02;
R4 detour2 >= thick+0.02; R5 best repair arm >= straight water+0.03;
R6 gate delta exactly 0.
If R1-R4 all break: serpentine-specific DROP in this repo; keep only
path-length=lag knob already covered by thick/detuned glue.
