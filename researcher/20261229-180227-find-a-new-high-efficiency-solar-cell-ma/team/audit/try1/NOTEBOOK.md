# Audit try1 notebook

## Decision
Verdict: PROBLEM.

Criteria that fail:
1. Baseline JV is Green et al. Prog. Photovolt. 2025 Tables v66, 34.85% (DOI 10.1002/pip.3919), not the best confirmed 2T perovskite/Si cell: Green et al. Joule 2026 Tables v69, 35.5% (DOI 10.1016/j.joule.2026.102753), Voc 1.995 V, Jsc 20.91 mA/cm2, FF 85.3%.
2. With the model's own gaps 1.68/1.12 eV, ASTM G173 AM1.5G gives 20.751 mA/cm2 in the bottom window. params jsc_bot_mA=21.3 and tandem Jsc=21.08 both exceed that bound if the top cell is opaque above 1.68 eV.

Criteria that pass:
- Both arms use evaluate() -> simulate(); only dEg_skin_eV differs (0 vs 0.04).
- No arm-name branch and no hard-coded PCE add-on.
- Simulated PCE 34.857% / 35.069% is below the AM1.5G 2T SQ ceiling 42.86% at 1.68/1.12 eV.

## Runs
Extracted model.py and params.json from BRIEF.md and executed simulate/evaluate at seed 0.
- evaluate(baseline,0) = 34.85695868745134
- evaluate(candidate,0) = 35.06859306540493
- Voc_rad_2T = 2.25876 V; Voc cap did not fire
- AM1.5G integral (pvlib ASTMG173.csv): Pin=1000.371 W/m2; J(E>1.68 eV)=23.060 mA/cm2; J(1.12-1.68 eV)=20.751 mA/cm2

## Not changed
model.py and params.json were left as given. This round is an audit.
