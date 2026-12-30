"""Print calibration, candidate, and sensitivity sweeps. Stdlib only."""
from __future__ import annotations

import copy
import json
from pathlib import Path

from model import evaluate, simulate

ROOT = Path(__file__).resolve().parent


def load_params():
    return json.loads((ROOT / "params.json").read_text())


def show(tag, p, seed=0):
    m = simulate(p, seed)
    print(
        f"{tag:28s} PCE={m['PCE_pct']:.4f}  Voc={m['Voc_V']:.4f}  "
        f"Jsc={m['Jsc_mA']:.4f}  FF={100*m['FF']:.2f}  "
        f"Rs0={m['Rs0_ohm_cm2']:.3f}  RsX={m['Rs_extra_ohm_cm2']:.3f}  "
        f"Voc_rad={m['Voc_rad_2T_V']:.4f}"
    )
    return m


def main():
    params = load_params()
    base = params["baseline"]
    cand = params["candidate"]
    print("=== calibration ===")
    print("1.997*21.08*0.828 =", 1.997 * 21.08 * 0.828)
    print("1.995*20.91*0.853 =", 1.995 * 20.91 * 0.853)
    mb = show("baseline", base)
    mc = show("candidate_default", cand)
    print("evaluate(baseline)", evaluate(base, 0))
    print("evaluate(candidate)", evaluate(cand, 0))
    print("dPCE", mc["PCE_pct"] - mb["PCE_pct"])
    print("dVoc_mV", 1000.0 * (mc["Voc_V"] - mb["Voc_V"]))
    print("dFF_pp", 100.0 * (mc["FF"] - mb["FF"]))
    print("same params as baseline via candidate keys, dEg=0")
    z = copy.deepcopy(cand)
    z["dEg_skin_eV"] = 0.0
    show("candidate_dEg0", z)

    print("\n=== 35.5% JV sensitivity (not the task baseline) ===")
    s = copy.deepcopy(base)
    s.update(
        {
            "jsc_top_mA": 20.91,
            "jsc_bot_mA": 21.10,
            "voc_top_cal_V": 1.273,
            "voc_bot_cal_V": 0.722,
            "target_ff": 0.853,
        }
    )
    show("sens_35p5_base", s)
    sc = copy.deepcopy(s)
    sc["dEg_skin_eV"] = 0.04
    show("sens_35p5_skin40", sc)

    print("\n=== sweep dEg x f_surf (split offsets, rho_c0=0.03) ===")
    print("dEg_meV  f_surf  PCE  dPCE  dVoc_mV  FF")
    for deg in (0.00, 0.02, 0.04, 0.06, 0.08, 0.09):
        for fs in (0.50, 0.70, 0.85):
            p = copy.deepcopy(base)
            p["dEg_skin_eV"] = deg
            p["f_surf"] = fs
            m = simulate(p, 0)
            print(
                f"{1000*deg:6.0f}  {fs:5.2f}  {m['PCE_pct']:.4f}  "
                f"{m['PCE_pct']-mb['PCE_pct']:+.4f}  "
                f"{1000*(m['Voc_V']-mb['Voc_V']):+6.2f}  {100*m['FF']:.2f}"
            )

    print("\n=== sweep rs_skin at default candidate ===")
    for rs in (0.0, 0.1, 0.25, 0.5):
        p = copy.deepcopy(cand)
        p["rs_skin_ohm_cm2"] = rs
        m = simulate(p, 0)
        print(
            f"rs_skin={rs:.2f}  PCE={m['PCE_pct']:.4f}  dPCE={m['PCE_pct']-mb['PCE_pct']:+.4f}  "
            f"FF={100*m['FF']:.2f}  Voc={m['Voc_V']:.4f}"
        )

    print("\n=== dEv_frac / suppress / full-gap / voc_bot ===")
    cases = []
    for frac in (0.3, 0.5, 0.7, 0.8):
        p = copy.deepcopy(cand)
        p["dEv_frac"] = frac
        cases.append((f"dEv_frac={frac}", p))
    p = copy.deepcopy(cand)
    p["suppress_kt_factor"] = 2.0
    cases.append(("depletion_2kT", p))
    p = copy.deepcopy(cand)
    p["dEg_skin_eV"] = 0.08
    p["f_surf"] = 0.85
    p["mirror_full_gap"] = 1.0
    p["rho_c0_ohm_cm2"] = 0.0
    cases.append(("brief_upper_80meV_f85", p))
    p = copy.deepcopy(cand)
    p["dEg_skin_eV"] = 0.08
    cases.append(("split_80meV", p))
    for vb in (0.700, 0.722, 0.740):
        p = copy.deepcopy(base)
        p["voc_bot_cal_V"] = vb
        p["voc_top_cal_V"] = 1.997 - vb
        cases.append((f"base_vocbot={vb}", p))
        q = copy.deepcopy(cand)
        q["voc_bot_cal_V"] = vb
        q["voc_top_cal_V"] = 1.997 - vb
        cases.append((f"cand_vocbot={vb}", q))
    for tag, p in cases:
        m = simulate(p, 0)
        print(
            f"{tag:28s} PCE={m['PCE_pct']:.4f}  Voc={m['Voc_V']:.4f}  "
            f"FF={100*m['FF']:.2f}  RsX={m['Rs_extra_ohm_cm2']:.3f}"
        )

    print("\n=== seed / sigma ===")
    p = copy.deepcopy(cand)
    p["skin_sigma_eV"] = 0.01
    p["n_patches"] = 200
    vals = [evaluate(p, s) for s in range(20)]
    vals_sorted = sorted(vals)
    print("n=20 mean", sum(vals) / len(vals), "min", vals_sorted[0], "max", vals_sorted[-1])
    print("p05", vals_sorted[1], "p95", vals_sorted[-2])


if __name__ == "__main__":
    main()
