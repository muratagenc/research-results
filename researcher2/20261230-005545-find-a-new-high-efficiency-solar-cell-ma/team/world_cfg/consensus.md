# Synthesis: world configs for the perovskite/silicon tandem baseline and five candidates (round 1)

grok was the leader and failed this round, so I'm writing this as acting leader. Nobody ran anything in the ai-simworld world: the brief allows text only (`BRIEF.md:37`). Every efficiency figure below is hand arithmetic, not world output.

## 1. Done so far

- **Brief read:** I read `BRIEF.md` lines 1–101 again for this synthesis. The world's allowed keys and ranges are at `BRIEF.md:16-25` and what it leaves out is at `BRIEF.md:26-28`.
- **Debye lengths:** haiku and gemini-hydrogen each recomputed them independently and got 20.6 nm at 1e17 cm⁻³ and 206 nm at 1e15 cm⁻³ (ε_r = 30, 298 K). This matches `BRIEF.md:11`.
- **Citations found by web search:** gemini, gemini-hydrogen, gemini-carbon and grok located the four papers behind the baseline and candidates (S15 33.1 %, HTL201 34.58 %, oxalatoborate 34.28 %, CsF in an all-perovskite cell). grok also read the S15 table S5 values from the PubMed Central page: 1.95 V, 20.5 mA/cm², FF 83.3 %, 33.3 %.
- **Baseline check by hand (re-checked for this synthesis):**
  - Currents: J_top = 0.93 × 23.45 × 0.9408 = 20.52 mA/cm². J_Si = (43.8 − 21.81) × 0.99 × 0.9408 = 20.48 mA/cm².
  - Voc: (1.388 + 0.02569·ln 0.0022) + (0.861 + 0.02569·ln 0.004) = 1.231 + 0.719 = 1.950 V.
  - Fill factor, using Green's empirical formulas: FF₀ = 0.8805. With R_s = 3.0 it falls to 0.850, and with R_sh = 3500 to 0.830.
  - Result: PCE ≈ 1.95 × 20.48 × 0.830 ≈ **33.15 %**, inside the 33.1 ± 0.3 % target.
  - The 23.45 / 43.8 mA/cm² photon fluxes come from gemini-carbon and are `[unverified]` by me. grok's interpolated value of 23.36 mA/cm² at 1.67 eV is close.
- **Files:** none created or changed.

## 2. Established

| Claim | Support | Checked by |
|---|---|---|
| S15 lab result: 1.95 V / 20.5 mA/cm² / FF 83.3 %; certified 33.1 % on a 0.999 cm² aperture; the stack already uses ALD SnO₂ | S15 table S5 and Methods | grok (primary page), gemini-carbon |
| HTL201 (Jia et al., *Nature* 644:912, 2025, DOI 10.1038/s41586-025-09333-z): certified 34.58 %, about 2 V. This **already beats the 33.1 % baseline** on the same metric | Nature listing; the 2.001 V / FF 83.79 % split comes only from pv-magazine and Ossila | grok, gemini, gemini-carbon, opus |
| Chen et al., *EES* 2026, DOI 10.1039/d6ee02285e: 34.28 % certified at 1.001 cm². No Voc/Jsc/FF split was found | Search result | grok, gemini, gemini-hydrogen |
| The CsF paper (DOI 10.1002/anie.202512989) is an **all-perovskite** 1.79 eV device, not a perovskite/silicon tandem | Abstract | grok, gemini |
| Validator rules: `deg_dt_ev_per_k` must lie in −0.002…0, but a wide-gap perovskite's real coefficient is positive, so set it to 0.0. Si takes `material` only | `BRIEF.md:18,21` | gemini-carbon; accepted by opus |
| Mobile ions, Debye screening and the bias-dependent photoshunt cannot be expressed in this world; `r_sh` is a constant shunt across the terminals | `BRIEF.md:26-28` | haiku, sonnet, gemini-hydrogen, gemini, opus |
| A Voc gain maps to ERE as ΔV = kT·ln(ERE ratio), with kT/q = 25.69 mV (59.16 mV per decade) | Standard detailed-balance relation | haiku, gemini, gemini-hydrogen |

## 3. Disputed

1. **Candidate 3: baseline config, or a higher `r_sh`?**
   - **Baseline copy** (haiku, sonnet, gemini-hydrogen, gemini, opus). Argument: S20's photoshunt R_p,photo(V) depends on bias and is a drift-diffusion effect. Raising the constant `r_sh` from 3500 to 10 000 adds about 0.5 pp that nothing measured supports.
   - **Raise `r_sh`** (grok to 8000, gemini-carbon to 10 000, each with re-matching). Argument: the lumped shunt is the only handle the world has, and the task asks us to express mechanisms where we can.
   - **What would settle it:** a measured R_p,photo or light-shunt value for an ion-suppressed wide-gap cell. **Decision for now:** baseline copy.
2. **How much candidate 5 cuts `parasitic_absorption`:**
   - grok: −0.007, assuming about 0.3 mA/cm² saved by thinning 10 nm of C60.
   - opus: −0.014. In the world, (1−p) scales both subcells, so a +0.3 mA/cm² gain in the matched (limiting) current needs Δp ≈ 0.3/20.5 × 0.96.
   - gemini-carbon: −0.018, assuming 0.8 mA/cm² over 43.8 mA/cm² for 15 nm of C60. But S15 uses 10 nm, so that over-credits.
   - **What would settle it:** a world run that checks the energy ledger, plus the primary Wang 2026 paper. That paper is `[unverified]`; only grok reported it.
3. **How much of each paper's Voc gain transfers:**
   - Candidate 1: haiku and sonnet would allow up to ×7.3 (the full +51 mV) as a ceiling; gemini suggests ×2.5–5; gemini-carbon and opus use ×3 (+28 mV); grok uses ×2.5 (+24 mV).
   - **What would settle it:** a measured Voc for HTL201 co-assembled with TTA. None exists, because the idea is novel. Using roughly half the gain is a judgement call.
4. **Candidate 2's absorption cost:**
   - gemini-carbon: lower the top `absorbed_fraction` to 0.928.
   - qwen: raise it to 0.985.
   - **Decision:** keep the baseline 0.93. qwen is right that the mechanism (uniform halides, slower crystallisation) gives no reason for an optical loss. But 0.985 would be a large current gain with no cost attached and would break current matching. qwen appears to have confused it with the Si value of 0.99.
5. **Which benchmark counts:**
   - The brief says 33.1 % (`BRIEF.md:6`).
   - opus, gemini and grok: the real class bar is at least 34.58 %. grok's 35.5 % for LONGi and my own memory of about 34.85 % are both `[unverified]`.

## 4. Plan

1. **Leader:** run the baseline JSON below in `solar.cell` at STC and record Voc, Jsc, FF, PCE and whether the energy ledger passes.
   - Success means PCE 33.1 ± 0.3 %, Voc 1.95 ± 0.01 V, Jsc 20.5 ± 0.2 mA/cm², FF 0.83 ± 0.01.
   - If it misses, re-tune only `r_s_ohm_cm2`. If Voc misses, re-tune the top-cell `ere`.
2. **Leader:** run the five candidate configs unchanged, one at a time, without combining any of them. Report each one's change from the world's baseline output and compare it with 34.58 %.
3. **Leader:** sensitivity runs with `r_sh` at 3500, 10 000 and 1e5, and the candidate 5 Δp at −0.007, −0.014 and −0.018. Report these as ranges and keep them out of the scored configs.
4. **grok** (or whoever recovers): fetch the primary text for Wang 2026 (C60 optics), the HTL201 J–V split and the Chen 2026 J–V split. Change the caps only if those numbers differ.
5. **Definition of done:** the world results table is written into the report with the evidence for each number.
6. **Rule 2 (shared library):** the hand-calibration routine (ERE from a Voc target; FF₀ with R_s/R_sh corrections) is generic. It should go into sharedlib once it is code. Nothing is built yet.

## 5. Risks & unknowns

- **No world run yet.** The world may calculate the radiative-limit Voc or the Si band edge differently, so the baseline could miss by ±0.4 % (gemini-carbon's estimate).
- **Candidate 5 proxy is physically rough** `[hypothesis]`. In reality, C60 mostly absorbs blue light that the perovskite would catch anyway, so only the top cell gains. A uniform cut in `p` also raises the Si current. It reproduces the matched-current gain, but not how the light is actually split between the cells.
- **Most costs are hypotheses.** The extra series resistance on every candidate (0.15–0.8 Ω·cm²) and the reflectance and `r_sh` costs on candidate 5 are judgement calls with no source behind them.
- **R_s does double duty.** The baseline's 3.0 Ω·cm² stands in for every fill-factor loss that isn't a shunt loss, not just the measured series resistance.
- **Metric mismatch.** S15 is certified on a 0.999 cm² aperture, and the certification temperature isn't stated (`BRIEF.md:6`).
- **No candidate wins.** By hand estimate the best is candidate 1 at about 33.5 %, below the 34.58 % class bar. That is a real negative result, not a bug.

## 6. Questions for Lead

None. The brief says not to end with questions for the Lead (`BRIEF.md:1,39`), so the open decisions are made in the JSON assumptions:
- the benchmark is 34.58 %;
- candidate 3 gets the baseline config;
- candidate 5 uses Δp = −0.014.

```json
{
 "baseline": {
  "config": {"junctions": [{"eg_ev": 1.67, "ere": 0.0022, "absorbed_fraction": 0.93, "deg_dt_ev_per_k": 0.0}, {"material": "Si", "ere": 0.004, "absorbed_fraction": 0.99}], "reflectance": 0.02, "parasitic_absorption": 0.04, "r_s_ohm_cm2": 3.0, "r_sh_ohm_cm2": 3500, "conditions": {"mode": "STC"}},
  "describes": "Xu et al., Sci. Adv. 2026, DOI 10.1126/sciadv.aei2945 (S15): inverted 1.67 eV perovskite with Me-4PACz:TTA buried SAM, 10 nm C60 / ALD SnO2 / IZO / MgFx, on textured SHJ silicon. Lab table S5: 1.95 V, 20.5 mA/cm2, FF 83.3%, 33.3%; certified 33.1% on 0.999 cm2. Hand estimate of this config (not a world run): Jtop 20.52, Jbot 20.48 mA/cm2 (slightly bottom-limited), Voc 1.231+0.719=1.950 V, FF ~0.830 (Green FF0 0.8805 with Rs and Rsh corrections), PCE ~33.1-33.15%. Re-tune only r_s if the world misses 33.1+/-0.3."
 },
 "candidates": [
  {"name": "HTL201:TTA co-assembled hole-selective SAM on the S15 textured SHJ tandem",
   "config": {"junctions": [{"eg_ev": 1.67, "ere": 0.0066, "absorbed_fraction": 0.93, "deg_dt_ev_per_k": 0.0}, {"material": "Si", "ere": 0.004, "absorbed_fraction": 0.99}], "reflectance": 0.02, "parasitic_absorption": 0.04, "r_s_ohm_cm2": 3.2, "r_sh_ohm_cm2": 3500, "conditions": {"mode": "STC"}},
   "cost_reasoning": "Effect: less buried-interface recombination, so top ERE x3 (+28 mV at kT/q=25.69 mV), about half of the +51 mV between HTL201 (2.001 V, Jia et al. Nature 644:912, 2025, Voc split from pv-magazine [unverified vs primary]) and S15 (1.95 V); transfer to a TTA co-assembly is [unverified]. Cost: r_s +0.2 ohm cm2 [hypothesis] because bulky noncoplanar TTA may dilute HTL201 packing and add tunnelling resistance. Optics unchanged: the SAM is under 2 nm. Hand estimate ~33.5%, below the 34.58% cap."},
  {"name": "Oxalatoborate (Na[B(C2O4)F2]) bulk additive in the TTA-buried 1.67 eV top cell",
   "config": {"junctions": [{"eg_ev": 1.67, "ere": 0.0055, "absorbed_fraction": 0.93, "deg_dt_ev_per_k": 0.0}, {"material": "Si", "ere": 0.004, "absorbed_fraction": 0.99}], "reflectance": 0.02, "parasitic_absorption": 0.04, "r_s_ohm_cm2": 3.15, "r_sh_ohm_cm2": 3500, "conditions": {"mode": "STC"}},
   "cost_reasoning": "Chen et al., EES 2026, DOI 10.1039/d6ee02285e: certified 34.28% at 1.001 cm2 on a stack without TTA; no Voc/Jsc/FF split available, so 34.28% is not used for calibration. Effect: fewer bulk and C60-side defects, top ERE x2.5 (+24 mV) [hypothesis]. Cost: r_s +0.15 ohm cm2 [hypothesis] for insulating salt residue at grain boundaries. absorbed_fraction kept at 0.93: the reported mechanism (slower crystallisation, uniform halides) gives no reason for an optical loss (against 0.928) and no sourced reason for a current gain (against 0.985). Parasitic absorption unchanged: dilute, wide-gap borate."},
  {"name": "Mobile-ion density reduction plus photoshunt-aware co-optimisation of bandgap, thickness and current mismatch",
   "config": {"junctions": [{"eg_ev": 1.67, "ere": 0.0022, "absorbed_fraction": 0.93, "deg_dt_ev_per_k": 0.0}, {"material": "Si", "ere": 0.004, "absorbed_fraction": 0.99}], "reflectance": 0.02, "parasitic_absorption": 0.04, "r_s_ohm_cm2": 3.0, "r_sh_ohm_cm2": 3500, "conditions": {"mode": "STC"}},
   "cost_reasoning": "Baseline config, because the mechanism cannot be expressed in this world (BRIEF.md:26-28). Mobile ions, Debye screening (20.6 vs 206 nm, computed) and the bias-dependent photoshunt R_p,photo(V) of S20 are drift-diffusion effects; r_sh is only a constant shunt across the terminals. Raising r_sh 3500->10000 without a measured value would invent ~0.5 pp. The baseline is already within 0.04 mA/cm2 of current matching, so re-matching gains nothing without a photoshunt model. The r_sh sensitivity is reported separately, not scored."},
  {"name": "Br-rich halide-inverted surface skin (CsF-type) at the perovskite/C60 interface of the S15 stack",
   "config": {"junctions": [{"eg_ev": 1.67, "ere": 0.0044, "absorbed_fraction": 0.93, "deg_dt_ev_per_k": 0.0}, {"material": "Si", "ere": 0.004, "absorbed_fraction": 0.99}], "reflectance": 0.02, "parasitic_absorption": 0.04, "r_s_ohm_cm2": 3.3, "r_sh_ohm_cm2": 3500, "conditions": {"mode": "STC"}},
   "cost_reasoning": "Li et al., Angew. Chem. 2025, DOI 10.1002/anie.202512989: single-junction Voc +56 mV in a 1.79 eV all-perovskite device, not a perovskite/silicon tandem. Effect: lower C60-side recombination, top ERE x2 (+18 mV); transfer [unverified]. Cost: r_s +0.3 ohm cm2 [hypothesis] for a conduction-band spike from the Br-rich skin plus fluoride tunnelling. Bulk band gap and absorption unchanged: the skin is a few nm thick, far thinner than the wavelength. Halide segregation is not modelled."},
  {"name": "Electron-permeable dipolar n-interlayer replacing most of the C60, under a plasma-free SnOx buffer (repaired #i56)",
   "config": {"junctions": [{"eg_ev": 1.67, "ere": 0.0022, "absorbed_fraction": 0.93, "deg_dt_ev_per_k": 0.0}, {"material": "Si", "ere": 0.004, "absorbed_fraction": 0.99}], "reflectance": 0.025, "parasitic_absorption": 0.026, "r_s_ohm_cm2": 3.8, "r_sh_ohm_cm2": 2500, "conditions": {"mode": "STC"}},
   "cost_reasoning": "S15 already uses ALD SnO2, so the SnOx buffer adds no gain, and S28 is an RPD SnOx TCO, not a plasma-free buffer. The only lever is cutting 10 nm of C60 to ~1 nm: ~0.3 mA/cm2 matched gain (Wang et al., ACS Energy Lett. 2026, as reported by grok; [unverified]). Parasitic absorption scales both subcells by (1-p), so dp = 0.3/20.5*0.96 = 0.014 (0.04 -> 0.026); this is a proxy for a top-cell-only gain re-split by matching. ERE unchanged: no molecule with dEc~0 and dEv>0.5 eV is identified. Costs [hypothesis]: r_s +0.8 ohm cm2 (tunnelling and lost lateral transport in C60); reflectance +0.005 (lost C60 optical-spacer role); r_sh 3500 -> 2500 (pinhole risk without a C60 buffer). Hand estimate: net about -0.1 pp."}
 ],
 "assumptions": [
  "The world's calibration target is S15 at 33.1% (BRIEF.md:6). The real class benchmark is HTL201 at a certified 34.58% (Jia et al., Nature 644:912, 2025), so a candidate must beat 34.58% to count as a gain; higher industry figures (~34.85-35.5%) are [unverified].",
  "All values were set by hand arithmetic, not world runs: AM1.5G flux 23.45 mA/cm2 above 1.67 eV and 43.8 mA/cm2 above 1.12 eV (from gemini-carbon, [unverified]); radiative-limit Voc 1.388 V (top) and 0.861 V (Si); FF0 0.8805.",
  "Top-cell deg_dt_ev_per_k is 0.0 because the real (positive) perovskite coefficient is outside the allowed range -0.002..0; no effect at STC. The Si junction uses material only.",
  "r_s of 3 ohm cm2 is a lumped stand-in for all fill-factor losses that are not shunt losses, not a measured series resistance.",
  "Each candidate's ERE gain is a partial transfer, capped at or below the Voc gain its source reports; candidates are scored one at a time, never combined.",
  "Candidate 3 gets the baseline config (team majority); a raised r_sh is reported only as a sensitivity run.",
  "Candidate 5 uses dp = -0.014 (opus); grok's -0.007 and gemini-carbon's -0.018 are sensitivity bounds.",
  "The pv-magazine and Ossila Voc/Jsc/FF numbers for HTL201 and the Wang 2026 C60 optics numbers are [unverified] against the primary papers."
 ],
 "left_out": [
  "Drift-diffusion, transport barriers (dEc, dEv), mobile ions, Debye screening, bias-dependent photoshunt, photon recycling, luminescent coupling, Urbach tails, Auger/SRH temperature dependence, degradation and stability.",
  "Spectral split of parasitic absorption (C60 removes mainly blue light that the top cell would absorb); the world applies one uniform p to both subcells.",
  "The 0.999 cm2 aperture versus the 1 cm2 designated area, and the actual cell temperature of the S15 certification.",
  "Certified J-V splits for S15 and Chen 2026; any perovskite/silicon tandem demonstration of the CsF skin; an identified dipolar n-type molecule for candidate 5; HTL201+TTA co-assembly data."
 ]
}
```