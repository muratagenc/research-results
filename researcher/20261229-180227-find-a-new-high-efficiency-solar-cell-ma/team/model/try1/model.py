"""2T perovskite/SHJ tandem: detailed-balance floor + multi-diode losses + Cl-skin.

Stdlib only. Baseline and candidate share evaluate(); differences come only from params.
Currents are A/cm^2 internally; params use mA/cm^2 where the name ends in _mA.
"""
from __future__ import annotations

import math
import random

Q = 1.602176634e-19
KB = 1.380649e-23
H = 6.62607015e-34
C = 2.99792458e8
T_STC = 298.15
PIN_MW = 100.0


def vt_of(t_k: float) -> float:
    return KB * t_k / Q


def j0_rad(eg_eV: float, t_k: float, geom: float = 1.0) -> float:
    """One-sided blackbody radiative J0 (A/cm^2), Wien form with x^2+2x+2."""
    kt = KB * t_k
    eg = eg_eV * Q
    flux = (
        2.0
        * math.pi
        / (H ** 3 * C ** 2)
        * kt
        * (eg * eg + 2.0 * eg * kt + 2.0 * kt * kt)
        * math.exp(-eg / kt)
    )
    return geom * Q * flux / 1.0e4


def voc_rad(jph: float, j0: float, t_k: float) -> float:
    return vt_of(t_k) * math.log(jph / j0 + 1.0)


def _exp_clip(x: float) -> float:
    if x > 80.0:
        return math.exp(80.0)
    if x < -80.0:
        return math.exp(-80.0)
    return math.exp(x)


def j_diode(v: float, terms: list, rsh: float) -> float:
    j = v / rsh
    for j0, n, vt in terms:
        j += j0 * (_exp_clip(v / (n * vt)) - 1.0)
    return j


def v_of_j(j: float, jph: float, terms: list, rsh: float) -> float:
    """Solve J = Jph - Jdiode(V) - V/Rsh by bisection."""
    lo, hi = -1.5, 3.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        j_out = jph - j_diode(mid, terms, rsh)
        if j_out > j:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def v2t(j: float, top: tuple, bot: tuple, rs: float) -> float:
    jph_t, terms_t, rsh_t = top
    jph_b, terms_b, rsh_b = bot
    return v_of_j(j, jph_t, terms_t, rsh_t) + v_of_j(j, jph_b, terms_b, rsh_b) - j * rs


def tandem_jsc(top: tuple, bot: tuple, rs: float) -> float:
    """Current at V_2T = 0."""
    j_hi = min(top[0], bot[0]) * 1.05
    lo, hi = 0.0, j_hi
    if v2t(0.0, top, bot, rs) <= 0.0:
        return 0.0
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        if v2t(mid, top, bot, rs) > 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def power_at(j: float, top: tuple, bot: tuple, rs: float) -> float:
    v = v2t(j, top, bot, rs)
    return j * v if v > 0.0 else 0.0


def mpp(top: tuple, bot: tuple, rs: float, jsc: float) -> tuple:
    npts = 180
    best_j, best_p = 0.0, 0.0
    jlim = 0.999 * jsc
    for i in range(npts + 1):
        j = jlim * i / npts
        p = power_at(j, top, bot, rs)
        if p > best_p:
            best_p, best_j = p, j
    a = max(0.0, best_j - jlim / npts)
    b = min(jlim, best_j + jlim / npts)
    gr = 0.5 * (math.sqrt(5.0) - 1.0)
    for _ in range(40):
        c = b - gr * (b - a)
        d = a + gr * (b - a)
        if power_at(c, top, bot, rs) < power_at(d, top, bot, rs):
            a = c
        else:
            b = d
    j_m = 0.5 * (a + b)
    p_m = power_at(j_m, top, bot, rs)
    v_m = p_m / j_m if j_m > 0.0 else 0.0
    return p_m, j_m, v_m


def iv_metrics(top: tuple, bot: tuple, rs: float, pin_mw: float) -> dict:
    voc = v2t(0.0, top, bot, rs)
    jsc = tandem_jsc(top, bot, rs)
    pmax, jmp, vmp = mpp(top, bot, rs, jsc)
    ff = pmax / (voc * jsc) if voc * jsc > 0.0 else 0.0
    pce = 100.0 * (pmax * 1000.0) / pin_mw  # pmax in W/cm^2; *1000 -> mW/cm^2
    return {
        "Voc_V": voc,
        "Jsc_mA": jsc * 1000.0,
        "FF": ff,
        "PCE_pct": pce,
        "Vmp_V": vmp,
        "Jmp_mA": jmp * 1000.0,
        "Rs_ohm_cm2": rs,
    }


def fit_rs(top: tuple, bot: tuple, ff_target: float, pin_mw: float) -> float:
    lo, hi = 0.0, 30.0
    ff_lo = iv_metrics(top, bot, lo, pin_mw)["FF"]
    ff_hi = iv_metrics(top, bot, hi, pin_mw)["FF"]
    if ff_target >= ff_lo:
        return lo
    if ff_target <= ff_hi:
        return hi
    for _ in range(36):
        mid = 0.5 * (lo + hi)
        ff = iv_metrics(top, bot, mid, pin_mw)["FF"]
        if ff > ff_target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def _skin_factors(p: dict, seed: int, vt: float) -> dict:
    deg0 = float(p["dEg_skin_eV"])
    sigma = float(p.get("skin_sigma_eV", 0.0))
    n_patches = int(p.get("n_patches", 1))
    dEv_frac = float(p["dEv_frac"])
    suppress_n = float(p.get("suppress_kt_factor", 1.0))
    full_gap = float(p.get("mirror_full_gap", 0.0)) >= 0.5
    rng = random.Random(seed)
    acc = {"htl_min": 0.0, "etl_min": 0.0, "htl_maj": 0.0, "etl_maj": 0.0}
    n = max(n_patches, 1)
    for _ in range(n):
        if sigma > 0.0:
            deg = max(0.0, rng.gauss(deg0, sigma))
        else:
            deg = max(0.0, deg0)
        dEv = dEv_frac * deg
        dEc = deg - dEv
        # Minority mirrors: HTL blocks electrons (dEc); ETL blocks holes (dEv).
        # mirror_full_gap=1 recovers the brief's upper bound exp(-dEg/kT) at both contacts.
        d_htl = deg if full_gap else dEc
        d_etl = deg if full_gap else dEv
        acc["htl_min"] += math.exp(-d_htl / (suppress_n * vt))
        acc["etl_min"] += math.exp(-d_etl / (suppress_n * vt))
        # Majority extraction: HTL holes see dEv; ETL electrons see dEc.
        acc["htl_maj"] += math.exp(-dEv / vt)
        acc["etl_maj"] += math.exp(-dEc / vt)
    for k in acc:
        acc[k] /= n
    return acc


def build_cells(p: dict, seed: int, apply_skin: bool) -> dict:
    t_k = float(p.get("T_K", T_STC))
    vt = vt_of(t_k)
    jph_t = float(p["jsc_top_mA"]) * 1.0e-3
    jph_b = float(p["jsc_bot_mA"]) * 1.0e-3
    voc_t = float(p["voc_top_cal_V"])
    voc_b = float(p["voc_bot_cal_V"])
    n_rad = 1.0
    n_bulk = float(p["n_bulk"])
    n_surf = float(p["n_surf"])
    n_bot = float(p["n_bot"])
    rsh_t = float(p["rsh_top_ohm_cm2"])
    rsh_b = float(p["rsh_bot_ohm_cm2"])
    eg_t = float(p["eg_top_eV"])
    eg_b = float(p["eg_bot_eV"])
    geom = float(p.get("rad_geom_factor", 1.0))
    f_surf = float(p["f_surf"])
    htl_share = float(p["htl_share_of_surf"])

    j0r_t = j0_rad(eg_t, t_k, geom)
    j0r_b = j0_rad(eg_b, t_k, geom)
    voc_rad_t = voc_rad(jph_t, j0r_t, t_k)
    voc_rad_b = voc_rad(jph_b, j0r_b, t_k)
    if voc_t >= voc_rad_t - 1.0e-4:
        raise ValueError("top calibration Voc is at or above the radiative limit")

    s_rad = _exp_clip(voc_t / vt) - 1.0
    s_bulk = _exp_clip(voc_t / (n_bulk * vt)) - 1.0
    s_surf = _exp_clip(voc_t / (n_surf * vt)) - 1.0
    j_nr = jph_t - j0r_t * s_rad - voc_t / rsh_t
    if j_nr <= 0.0:
        raise ValueError("non-radiative top current is not positive at calibration Voc")
    j0_bulk = ((1.0 - f_surf) * j_nr) / s_bulk
    j0_htl = (f_surf * htl_share * j_nr) / s_surf
    j0_etl = (f_surf * (1.0 - htl_share) * j_nr) / s_surf

    j0_bot = (jph_b - voc_b / rsh_b) / (_exp_clip(voc_b / (n_bot * vt)) - 1.0)
    if j0_bot < j0r_b:
        j0_bot = j0r_b

    skin = _skin_factors(p, seed, vt) if apply_skin else {
        "htl_min": 1.0, "etl_min": 1.0, "htl_maj": 1.0, "etl_maj": 1.0
    }
    jsc_loss = float(p.get("skin_jsc_loss_frac", 0.0)) if apply_skin else 0.0
    jph_t_use = jph_t * (1.0 - jsc_loss)

    terms_t = [
        (j0r_t, n_rad, vt),
        (j0_bulk, n_bulk, vt),
        (j0_htl * skin["htl_min"], n_surf, vt),
        (j0_etl * skin["etl_min"], n_surf, vt),
    ]
    terms_b = [(j0_bot, n_bot, vt)]
    top = (jph_t_use, terms_t, rsh_t)
    bot = (jph_b, terms_b, rsh_b)

    rho0 = float(p.get("rho_c0_ohm_cm2", 0.0))
    rs_skin = float(p.get("rs_skin_ohm_cm2", 0.0)) if apply_skin else 0.0
    rs_maj = 0.0
    if apply_skin and rho0 > 0.0:
        rs_maj = rho0 * (1.0 / max(skin["htl_maj"], 1.0e-12) - 1.0)
        rs_maj += rho0 * (1.0 / max(skin["etl_maj"], 1.0e-12) - 1.0)

    return {
        "top": top,
        "bot": bot,
        "j0r_t": j0r_t,
        "j0r_b": j0r_b,
        "j0_bulk": j0_bulk,
        "j0_htl": j0_htl,
        "j0_etl": j0_etl,
        "j0_bot": j0_bot,
        "voc_rad_t": voc_rad_t,
        "voc_rad_b": voc_rad_b,
        "j_nr": j_nr,
        "skin": skin,
        "rs_extra": rs_maj + rs_skin,
        "vt": vt,
        "t_k": t_k,
    }


def simulate(params: dict, seed: int = 0) -> dict:
    pin = float(params.get("pin_mW_cm2", PIN_MW))
    base = build_cells(params, seed, apply_skin=False)
    rs0 = fit_rs(base["top"], base["bot"], float(params["target_ff"]), pin)
    live = build_cells(params, seed, apply_skin=True)
    rs = rs0 + live["rs_extra"]
    m = iv_metrics(live["top"], live["bot"], rs, pin)
    voc_t = v_of_j(0.0, live["top"][0], live["top"][1], live["top"][2])
    voc_b = v_of_j(0.0, live["bot"][0], live["bot"][1], live["bot"][2])
    j0_sum_skin = live["j0_htl"] * live["skin"]["htl_min"] + live["j0_etl"] * live["skin"]["etl_min"]
    # Ceiling if every non-radiative channel vanished: remaining gap is radiative.
    dv_ceiling = (live["voc_rad_t"] + live["voc_rad_b"]) - (
        float(params["voc_top_cal_V"]) + float(params["voc_bot_cal_V"])
    )
    m.update(
        {
            "Voc_top_V": voc_t,
            "Voc_bot_V": voc_b,
            "Voc_rad_top_V": live["voc_rad_t"],
            "Voc_rad_bot_V": live["voc_rad_b"],
            "Voc_rad_2T_V": live["voc_rad_t"] + live["voc_rad_b"],
            "dVoc_to_rad_V": dv_ceiling,
            "Rs0_ohm_cm2": rs0,
            "Rs_extra_ohm_cm2": live["rs_extra"],
            "j0_rad_top": live["j0r_t"],
            "j0_bulk": live["j0_bulk"],
            "j0_surf_skin": j0_sum_skin,
            "skin": live["skin"],
        }
    )
    # Hard radiative cap on reported Voc (numerical safety).
    if m["Voc_V"] > m["Voc_rad_2T_V"] + 1.0e-6:
        m["Voc_V"] = m["Voc_rad_2T_V"]
    return m


def evaluate(params: dict, seed: int) -> float:
    return simulate(params, seed)["PCE_pct"]
