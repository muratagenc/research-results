# Model round notebook

## Decisions
- Task baseline is the pack 34.9% bar. Green et al., Prog. Photovolt. 33, 795 (2025), DOI 10.1002/pip.3919, Table 4: 34.85±0.3%, 1.0049 cm² da, Voc 1.997 V, Jsc 21.08 mA/cm², FF 82.8%, NREL 5/24.
- Live comparison only: Green et al., Joule (2026), DOI 10.1016/j.joule.2026.102753, Table 4: 35.5±1.1%, 1.003 cm² da, 1.995 V, 20.91 mA/cm², FF 85.3%, ESTI 4/26. Product 35.58%.
- Rejected brief calibration to 1.995/20.91/85.3 for evaluate(baseline): that JV is the 35.5% cell.
- Rejected default exp(-dEg/kT) at both contacts. Default uses split offsets, dEv_frac=0.5 [unverified], dEg=40 meV (1.72 vs 1.68).
- Separate n: rad 1, bulk 1.5, surf 1.2, bot 1.0. Rs fitted so baseline FF=0.828.

## Runs
Command: `python3 run_sweep.py` in this folder.
- evaluate(baseline,0) = 34.85696
- evaluate(candidate,0) = 35.06859
- dVoc = +15.95 mV; dFF = -0.16 pp; dPCE = +0.212 pp
- Radiative 2T Voc at 1.68/1.12 eV and 21.08 mA/cm² = 2.2588 V
- rs_skin=0.5 ohm cm² nearly cancels the default gain (dPCE +0.004)
- Brief upper bound (80 meV, f_surf=0.85, full gap both sides, no barrier) = 35.7677%

## Open
- Top/bottom Voc split, n values, f_surf, dEv_frac, rho_c0 are assumptions.
- Eg of the LONGi record cells is not in the Green tables.
