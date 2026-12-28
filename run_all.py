# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Entry point: run both frozen seed sets and write RESULTS_V7.json."""
import json

from v7_water_glue import ARMS, claims, run_set


def main():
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


if __name__ == "__main__":
    main()
