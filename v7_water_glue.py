# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""V7: transform water between hexagons for glue. Classical toy.

Water is not inside the mirror (V1, 4/10): it sits BETWEEN hex
cells as an interstitial glue. Coupling between neighbour cells
passes only through glue edges whose lag is transformed by the
refractive index n, the edge direction dx, the glue thickness,
and (transformed arm) the layer sign s_l -- the V1 break was the
lag sign not flipping with the layer.

See PREREG_V7.md, frozen before the first V7 run.
"""
import numpy as np

RADIUS = 3
N_LAYERS = 3
DIRS = [(1, 0), (1, -1), (0, -1), (-1, 0), (-1, 1), (0, 1)]
CELLS = [(q, r) for q in range(-RADIUS, RADIUS + 1)
         for r in range(-RADIUS, RADIUS + 1)
         if abs(q + r) <= RADIUS]
INDEX = {c: i for i, c in enumerate(CELLS)}
N_CELLS = len(CELLS)                      # 37
X = np.array([q + r / 2.0 for q, r in CELLS])
PHI = (np.pi / 6.0) * X                   # home identity pattern
BETA = (np.pi / 6.0) / 1.33               # water lag = home gradient
K_GLUE = 1.8
K_LAY = 0.6
K_TOT = K_GLUE + K_LAY                    # 2.4, every arm
G_PULL = 0.30                             # gravity-proxy label only
DT = 0.05
T = 60.0
SIGMA_OMEGA = 0.25

# Directed glue edges (i, j, dx): j neighbour of i.
EDGES = []
for i, (q, r) in enumerate(CELLS):
    for dq, dr in DIRS:
        j = INDEX.get((q + dq, r + dr))
        if j is not None:
            EDGES.append((i, j, X[j] - X[i]))
DEG = np.zeros(N_CELLS)
for i, j, dx in EDGES:
    DEG[i] += 1
EI = np.array([e[0] for e in EDGES])
EJ = np.array([e[1] for e in EDGES])
EDX = np.array([e[2] for e in EDGES])

# Scrambled glue geometry: same edge count, random pairs, dx shuffled.
_rng_scr = np.random.default_rng(777)
SCR_I = _rng_scr.integers(0, N_CELLS, size=len(EDGES))
SCR_J = _rng_scr.integers(0, N_CELLS, size=len(EDGES))
SCR_DX = _rng_scr.permutation(EDX)
SCR_DEG = np.maximum(np.bincount(SCR_I, minlength=N_CELLS), 1)

# Sham glue: random phase lag per directed edge.
_rng_sham = np.random.default_rng(999)
SHAM_ALPHA = _rng_sham.uniform(-np.pi, np.pi, size=len(EDGES))


def gate_accept(fingerprint_match, consent, metric):
    """Identity AND consent gate. The metric never gates."""
    return bool(fingerprint_match and consent)


def gate_delta():
    """Accepted forged/no-consent readouts over a metric sweep."""
    accepted = 0
    for metric in np.linspace(0.0, 1.0, 101):
        for match, consent in [(False, True), (True, False),
                               (False, False)]:
            if gate_accept(match, consent, metric):
                accepted += 1
    return accepted


def run_arm(seed, n_index=1.33, signs=(1, -1, 1), transformed=True,
            thickness=1.0, glue="water", alpha_override=None):
    """One paired-seed run. Returns dict of metrics at T."""
    rng = np.random.default_rng(seed)
    omega = rng.normal(0.0, SIGMA_OMEGA, size=(N_LAYERS, N_CELLS))
    theta = rng.uniform(-np.pi, np.pi, size=(N_LAYERS, N_CELLS))
    s = np.array(signs, dtype=float)

    if glue == "scrambled":
        ei, ej, edx, deg = SCR_I, SCR_J, SCR_DX, SCR_DEG
    else:
        ei, ej, edx, deg = EI, EJ, EDX, DEG

    # Lag per layer per edge.
    if glue == "direct":
        alpha = np.zeros((N_LAYERS, len(ei)))
    elif glue == "sham":
        alpha = np.tile(SHAM_ALPHA, (N_LAYERS, 1))
    elif alpha_override is not None:
        alpha = np.full((N_LAYERS, len(ei)), alpha_override)
    else:
        base = n_index * BETA * thickness * edx
        sign_factor = s if transformed else np.ones(N_LAYERS)
        alpha = sign_factor[:, None] * base[None, :]

    steps = int(T / DT)
    for _ in range(steps):
        d = omega.copy()
        # Glue coupling between hex cells (only channel).
        contrib = np.sin(theta[:, ej] - theta[:, ei] - alpha)
        glue_term = np.zeros_like(theta)
        for l in range(N_LAYERS):
            np.add.at(glue_term[l], ei, contrib[l])
        d += (K_GLUE / deg[None, :]) * glue_term
        # Interlayer coupling with energy-inversion sign.
        for l in range(N_LAYERS):
            neigh = [lp for lp in (l - 1, l + 1) if 0 <= lp < N_LAYERS]
            for lp in neigh:
                d[l] += (K_LAY / len(neigh)) * (s[l] * s[lp]) * \
                    np.sin(theta[lp] - theta[l])
        # Gravity-proxy pull toward signed home pattern (label only).
        d += G_PULL * np.sin(s[:, None] * PHI[None, :] - theta)
        theta = theta + DT * d

    fid = [abs(np.mean(np.exp(1j * (theta[l] - s[l] * PHI))))
           for l in range(N_LAYERS)]
    hist, _ = np.histogram(np.mod(theta.ravel(), 2 * np.pi),
                           bins=12, range=(0, 2 * np.pi))
    p = hist / hist.sum()
    p = p[p > 0]
    diversity = float(-np.sum(p * np.log(p)) / np.log(12))
    return {"fidelity": float(np.mean(fid)),
            "fidelity_layers": [float(x) for x in fid],
            "diversity": diversity}


ARMS = {
    "water_glue": dict(),
    "direct": dict(glue="direct"),
    "air_glue": dict(n_index=1.00),
    "scrambled_glue": dict(glue="scrambled"),
    "untransformed": dict(transformed=False),
    "allplus": dict(signs=(1, 1, 1)),
    "thin_glue": dict(thickness=0.5),
    "thick_glue": dict(thickness=1.8),
    "detuned_glue": dict(n_index=2.00),
    "pi_trap": dict(alpha_override=np.pi),
    "pi_trap_offset": dict(alpha_override=np.pi + 0.10),
    "sham_glue": dict(glue="sham"),
}


def run_set(seeds):
    """Mean metrics per arm over a seed set (paired seeds)."""
    out = {}
    for name, kw in ARMS.items():
        rows = [run_arm(seed, **kw) for seed in seeds]
        out[name] = {k: float(np.mean([r[k] for r in rows]))
                     for k in ("fidelity", "diversity")}
    return out


def claims(res):
    """Evaluate frozen PREREG_V7 claims G1-G10 on one seed set."""
    f = {k: v["fidelity"] for k, v in res.items()}
    return {
        "G1_glue_beats_direct": f["water_glue"] >= f["direct"] + 0.03,
        "G2_water_beats_air": f["water_glue"] >= f["air_glue"] + 0.03,
        "G3_geometry_specific": f["water_glue"] >= f["scrambled_glue"] + 0.03,
        "G4_transformed_lag": f["water_glue"] >= f["untransformed"] + 0.03,
        "G5_sticks_not_erase": f["water_glue"] >= 0.70
                               and res["water_glue"]["diversity"] >= 0.50,
        "G6_interior_optimum": f["water_glue"] >= f["thin_glue"] + 0.02
                               and f["water_glue"] >= f["thick_glue"] + 0.02
                               and f["water_glue"] >= f["detuned_glue"] + 0.02,
        "G7_inversion_recovery": abs(f["water_glue"] - f["allplus"]) <= 0.05,
        "G8_pi_trap_glue": f["pi_trap"] <= 0.35
                           and f["pi_trap_offset"] < f["pi_trap"] + 0.05,
        "G9_sham_destroys": f["water_glue"] >= f["sham_glue"] + 0.10,
        "G10_gate_delta_zero": gate_delta() == 0,
    }


if __name__ == "__main__":
    import json
    v7 = run_set(range(2000, 2064))
    audit = run_set(range(3000, 3064))
    c_v7, c_audit = claims(v7), claims(audit)
    out = {"v7_seeds_2000_2063": v7, "audit_seeds_3000_3063": audit,
           "claims_v7": c_v7, "claims_audit": c_audit,
           "score_v7": f"{sum(c_v7.values())}/10",
           "score_audit": f"{sum(c_audit.values())}/10"}
    with open("RESULTS_V7.json", "w") as fh:
        json.dump(out, fh, indent=2)
    for name in ARMS:
        print(f"{name:18s} F v7={v7[name]['fidelity']:.3f} "
              f"audit={audit[name]['fidelity']:.3f} "
              f"div={v7[name]['diversity']:.3f}")
    print("claims v7   ", c_v7, out["score_v7"])
    print("claims audit", c_audit, out["score_audit"])
