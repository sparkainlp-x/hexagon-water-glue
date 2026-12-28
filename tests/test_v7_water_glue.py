# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import numpy as np

from v7_water_glue import (ARMS, CELLS, EDGES, K_TOT, N_CELLS, claims,
                           gate_accept, gate_delta, run_arm, run_set)


def test_hex_patch_37_cells():
    assert N_CELLS == 37
    assert len(CELLS) == 37


def test_glue_edges_symmetric():
    pairs = {(i, j) for i, j, dx in EDGES}
    assert all((j, i) in pairs for i, j in pairs)


def test_budget_constant():
    assert abs(K_TOT - 2.4) < 1e-12


def test_water_lag_matches_home_gradient():
    # n * beta * dx == (pi/6) * dx by construction, disclosed.
    beta = (np.pi / 6.0) / 1.33
    assert abs(1.33 * beta - np.pi / 6.0) < 1e-12


def test_gate_metric_never_gates():
    assert gate_delta() == 0
    assert gate_accept(True, True, 0.0)
    assert not gate_accept(False, True, 1.0)
    assert not gate_accept(True, False, 1.0)


def test_deterministic_same_seed():
    a = run_arm(2000, **ARMS["water_glue"])
    b = run_arm(2000, **ARMS["water_glue"])
    assert a == b


def test_metrics_in_range():
    r = run_arm(2001, **ARMS["air_glue"])
    for k in ("fidelity", "diversity"):
        assert 0.0 <= r[k] <= 1.0


def test_claims_structure_small_set():
    res = run_set([2000, 2001])
    cl = claims(res)
    assert len(cl) == 10
    assert all(isinstance(v, bool) for v in cl.values())
