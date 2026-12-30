# Team synthesis: world configs, fix round (try1)

**Overall result:** no candidate has been run in the world yet, and none is likely to beat the class record there. By my hand estimate (not a world run), the best candidate gains about +0.5 pp over the 33.1 % baseline. Beating Jia's certified 34.58 % would need about +1.5 pp plus the world's calibration error.

## 1. Done so far

- **Nothing has been run in the world, and no files were changed.** The task is text-only (`BRIEF.md:37`). Every efficiency figure below is a hand estimate.
- **I re-read `BRIEF.md` and confirmed the line numbers** that haiku, sonnet, gemini, gemini-hydrogen and gemini-carbon reported:
  - The baseline (33.1 %) is on `:6`.
  - The candidates are on `:9–13`.
  - The world's parameter keys are on `:16–25`.
  - The world's omission list is on `:26–28`.
  - The critique at `:39` uses old line numbers. It places Jia at `:10` (actually `:9`), Chen at `:6` (actually `:10`), the omissions at `:23–25` (actually `:26–28`), and gives candidate 3 as "`:7 vs :4`". Line 7 is blank.
  - Candidate 3's text is cut off mid-word at `:11` ("re-optimised afte").
  - grok-4.6's JSON still cites `BRIEF.md:4` and `:23-25`, so it is stale. grok's final JSON uses the correct lines.
- **Arithmetic by team members:**
  - kT/q = 25.69 mV at 298.15 K. grok says it ran `python3` and got 25.693 mV; I did not see the output.
  - ERE ratio = exp(ΔVoc / (kT/q)):

    | ΔVoc | ERE factor |
    |---|---|
    | +16 mV | ×1.86 |
    | +51 mV | ×7.3 |
    | +56 mV | ×8.8 |
    | −60 mV | ×0.097 |
    | −20 mV | ×0.459 |

  - Haiku recomputed the Debye lengths: 20.6 nm at 1e17 cm⁻³ and 206 nm at 1e15 cm⁻³.
- **My check of the baseline hand estimate.** The inputs are the team's unverified figures (radiative Voc 1.388 V for the top cell and 0.861 V for Si):
  - Top cell: 1.388 + 0.02569·ln(0.0022) = 1.231 V.
  - Si: 0.861 + 0.02569·ln(0.004) = 0.719 V.
  - The sum, 1.950 V, matches S15's Table S5 value (as reported by grok and grok-4.6). The estimate is consistent with its inputs, but the inputs are not checked against the world.

## 2. Established (well supported)

| Claim | Support | Checked by |
|---|---|---|
| S15 (Xu et al., *Sci. Adv.* 2026, DOI 10.1126/sciadv.aei2945) is the **calibration anchor only**: certified 33.1 %, lab 33.3 %, 1.95 V / 20.5 mA cm⁻² / FF 83.3 % | `BRIEF.md:6`; PMC Table S5 | grok, grok-4.6, gemini |
| Better certified 2T perovskite/Si cells exist: Jia 34.58 % (1.004 cm²) and Chen 34.28 % (1.001 cm²); Green et al. tables v69 list LONGi at 35.5 % (1.003 cm²) | Nature 644:912 (2025); EES 2026 DOI 10.1039/d6ee02285e; Joule v69. grok and gemini say they checked v69; **I have not** | grok, gemini, gemini-hydrogen |
| Score each candidate as its change in efficiency (Δpp) against the world's baseline, not against an absolute 34.58 % floor | Logic of a world calibrated to 33.1 % | everyone |
| Candidates 1, 2 and 4 get **no** extra series resistance (r_s penalty) | Jia Fig. 3c: lower Rs and smaller pFF–FF gap for HTL201; Chen: faster extraction, FF 86.22 % [unverified vs EES PDF]; Li: FF 80.45 → 85.44 % | everyone; Li's FF disputed by gemini (see §3) |
| Candidate 3's ion and photoshunt mechanism **cannot be expressed** in this world, and must not be scored as a tested 0 pp | `BRIEF.md:26–28` (no drift-diffusion); r_sh is a fixed terminal shunt (`:23`) | everyone |
| The correct source for candidate 5 is Huang et al., *ACS Energy Lett.* 2026, 11, 3250, DOI 10.1021/acsenergylett.5c04082. Unprotected 1 nm C60 costs −60 mV; PMMA recovers about 40 mV; reflection change is negligible; bottom-cell quantum efficiency is unchanged | Huang abstract and text | grok, grok-4.6, gemini, gemini-hydrogen |
| For candidate 1, the like-for-like SAM effect is **+16 mV** (HTL201 1.983 V vs Me-4PACz 1.967 V average, Jia SI Table 6, without EDAI), not the +51 mV gap between Jia's device and S15. Jia's gap is also wider (PL 733 nm ≈ 1.69 eV) | Jia SI | grok (only one checker) |
| qwen's proposed `dipole_moment_eV_A` key is not allowed | `BRIEF.md:16` says unknown keys are refused | me |

## 3. Disputed

**A. Candidate 5: can the optical gain be expressed?**
- **grok and grok-4.6 say no.** A broadband `parasitic_absorption` cut also feeds the silicon cell, which Huang's optics contradict. Their scored config is therefore recombination loss only (ere 0.0010), with no optical gain.
- **gemini-carbon and gemini say yes,** if the cut is sized so the tandem current rises by no more than +0.24 mA cm⁻².
- **My judgement: gemini-carbon is right.** The critique objected to an *un-rematched* cut. Huang did rematch, by thinning the perovskite, and measured a tandem gain of +0.24 (abstract) or +0.3 (average) mA cm⁻² against a 10 nm C60 reference. S15 also uses 10 nm C60.
  - After rematching, the blue light C60 no longer absorbs ends up split across both subcells. A broadband cut that raises both subcells by about +0.24 adds the same number of absorbed photons (about 0.48 mA cm⁻² in total).
  - Size of the cut: dJ/dp ≈ 20.48 / 0.94 ≈ 21.8 mA cm⁻² per unit of p, so Δp ≈ −0.011, giving p = 0.04 → 0.029.
  - Leaving the measured gain out would underscore the candidate against its own source.
- **What would settle it:** a world run showing the change in Jsc ≤ +0.24 and an energy ledger that closes.

**B. Candidate 5: series resistance.**
- **grok** keeps r_s at 3.0: IZO carries lateral current, and Huang gives no Ω cm² value.
- **gemini-carbon** adds +0.1 to +0.2, labelled hypothesis.
- **My call: +0.1.** Huang reports Rs rising with thinner C60, so the *direction* is sourced. `BRIEF.md:35` forbids leaving a cost at zero against a source. The *size* is a hypothesis.

**C. Candidate 2: ERE factor.**
- **grok** uses ×2.0 (+17.8 mV), labelled hypothesis.
- **gemini-carbon** gives ×1.79 to ×2.55.
- **haiku and sonnet** say keep the baseline value unless a same-study Voc gain is verified.
- The strongest argument for caution: Chen's control Voc is not in the EES abstract, so even +24 mV is a cross-stack upper bound.
- **My call:** keep ×2.0 as an explicitly labelled hypothesis and add a sensitivity run at ×1.0 to ×2.55.
- **What would settle it:** Chen's EES J–V table (control vs additive).

**D. Candidate 4: ERE factor and an absorption cost.**
- Factors proposed:
  - grok, sonnet and I: ×3, about half of Li's +56 mV.
  - grok-4.6: ×2, half of the 34 meV QFLS recovery, but grok could not find those QFLS numbers.
  - gemini-carbon: ×1.8 to ×3.2.
- gemini-carbon also wants a small absorbed_fraction cut for the wider-gap skin. grok rejects it because Li's Jsc *rose* (17.65 → 17.87).
- gemini reports Li's FF as about 84.3 to 84.7 %, not 85.44 %. This does not change the config, because FF is not credited anyway.
- **My call:** ×3 central, with a sensitivity range of ×2 to ×8.8. No absorption cost, because the source shows a current gain.
- Keep in mind: this candidate gets the largest gain from the least transferable evidence (a 1.79 eV all-perovskite single junction).

**E. Candidate 3: should the bandgap/absorbed_fraction sweep be run at all?**
- **gemini** says run it as a separate experiment.
- **opus (me) and grok** say leave it unscored. Without a photoshunt model, the same sweep is equally available to the baseline, so it measures nothing about this mechanism.
- **Resolution:** leave it unscored. Any sweep must be applied to the baseline as well.

**F. Rejected:** qwen's reflectance and r_sh penalties for candidate 5. They have no source, and Huang reports negligible reflection change.

## 4. Plan

1. **Leader (or a runner allowed to execute):** run the baseline config at STC. Success means 33.1 ± 0.3 % and Voc 1.95 ± 0.01 V. If it misses, retune **r_s only** and record the calibration error ε.
2. Run candidates 1, 2, 4 and 5 (the configs in the JSON below), each one alone. Report PCE, Voc, Jsc, FF, Δpp against the baseline, and whether the energy ledger passed.
3. Run sensitivities:
   - candidate 1: ere 0.0030;
   - candidate 2: ere 0.0022 and 0.0056;
   - candidate 4: ere 0.0044 and 0.0194;
   - candidate 5: ere 0.0022 and 0.00021, r_s 3.0 and 3.2, and p 0.04 (no optical credit).
4. A candidate counts as a gain only if Δpp > ε. Report it as able to beat the class record only if Δpp > (34.58 − 33.1) + ε ≈ 1.48 + ε, or > 2.4 + ε if v69's 35.5 % is accepted.
5. Mark candidate 3 NOT_TESTED / not expressible in the report.
6. Separately: fetch Chen's EES J–V table and Li's full text to firm up candidates 2 and 4.

**Hand-estimated deltas** (my own, not world output; proportional Voc and Jsc changes at fixed FF):

| Candidate | Estimate |
|---|---|
| 1 | ≈ +0.27 pp |
| 2 | ≈ +0.30 pp |
| 4 | ≈ +0.48 pp |
| 5 | ≈ −0.34 pp (Voc) + 0.39 pp (Jsc) − 0.04 pp (Rs) ≈ 0 pp |

These are all below the ~1.5 pp needed to beat the record, so the honest expected outcome is "no candidate beats the certified record in this world".

## 5. Risks and unknowns

- The photon fluxes (23.45 and 43.8 mA cm⁻²) and radiative Voc values have not been checked against the world's spectrum, so calibration could miss.
- The Voc-to-ERE conversion assumes ideality factor n = 1 and that all of the change happens in the top cell. The mapping inside the world has not been checked against its source code (haiku raised this).
- r_s = 3.0 stands in for all non-shunt FF losses. Not crediting the FF gains reported for candidates 1, 2 and 4 makes them look worse than the sources suggest (a conservative bias).
- Chen's Voc/Jsc/FF come only from a CSPV abstract [unverified vs EES PDF]. The Green v69 35.5 % figure was not checked by me. Jia SI Table 6 was checked by only one member (grok).
- Candidate 5's dipolar n-type molecule (ΔE_C ≈ 0, ΔE_V > 0.5 eV) has not been identified [hypothesis]. The config models Huang's PMMA/1 nm C60 analog instead.
- Transfer of every mechanism onto the S15 stack (which already includes TTA) is untested. Novelty is unverified for all candidates.

## 6. Questions for Lead (defaults assumed, so the work is not blocked)

- Should the record bar be 34.58 % (Jia) or 35.5 % (v69)? **Default:** report both.
- Should candidate 5 be scored with the rematched optical credit (p 0.029)? **Default:** yes, with p 0.04 as a sensitivity run.

```json
{
  "baseline": {
    "config": {"junctions": [{"eg_ev": 1.67, "ere": 0.0022, "absorbed_fraction": 0.93, "deg_dt_ev_per_k": 0.0}, {"material": "Si", "ere": 0.004, "absorbed_fraction": 0.99}], "reflectance": 0.02, "parasitic_absorption": 0.04, "r_s_ohm_cm2": 3.0, "r_sh_ohm_cm2": 3500, "conditions": {"mode": "STC"}},
    "describes": "CALIBRATION ANCHOR, not class SOTA (BRIEF.md:6). Xu et al., Sci. Adv. 2026, DOI 10.1126/sciadv.aei2945: inverted ~1.67 eV perovskite, Me-4PACz:TTA buried SAM, 10 nm C60 / ALD SnO2 / IZO on textured SHJ. Table S5: 1.95 V, 20.5 mA/cm2, FF 83.3%, 33.3% lab; certified 33.1% on 0.999 cm2. Hand estimate (no world run, unverified fluxes): Jtop 20.517, Jbot 20.483 mA/cm2, Voc 1.231+0.719=1.950 V. Better certified 2T P/Si cells exist (Jia et al., Nature 644:912, 2025, 34.58%; Chen et al., EES 2026, DOI 10.1039/d6ee02285e, 34.28%; Green et al. tables v69 LONGi 35.5% [unverified by leader]). Candidates are scored as delta vs this world's baseline; retune only r_s if the world misses 33.1+/-0.3%."
  },
  "candidates": [
    {
      "name": "HTL201:TTA co-assembled hole-selective SAM on the S15 textured SHJ tandem",
      "config": {"junctions": [{"eg_ev": 1.67, "ere": 0.0041, "absorbed_fraction": 0.93, "deg_dt_ev_per_k": 0.0}, {"material": "Si", "ere": 0.004, "absorbed_fraction": 0.99}], "reflectance": 0.02, "parasitic_absorption": 0.04, "r_s_ohm_cm2": 3.0, "r_sh_ohm_cm2": 3500, "conditions": {"mode": "STC"}},
      "cost_reasoning": "Jia et al., Nature 644, 912-919 (2025), DOI 10.1038/s41586-025-09333-z: certified 34.58% at 1.004 cm2. Effect uses the within-study SAM delta (SI Table 6, no EDAI): HTL201 1.983 V vs Me-4PACz 1.967 V average = +16 mV, ERE x1.86 at kT/q=25.69 mV, top ere 0.0022->0.0041. The +51 mV gap to S15 is cross-stack and includes Jia's ~1.69 eV gap, so it is only an upper bound. Transfer onto HTL201:TTA co-assembly [unverified]; novelty [unverified]. Cost: r_s stays 3.0 because Jia Fig. 3c reports lower Rs and a smaller pFF-FF gap for HTL201, and TTA is already in the baseline (old +0.2 was opposite the source). Optics unchanged: molecular monolayer. Sensitivity: ere 0.0030."
    },
    {
      "name": "Oxalatoborate (Na[B(C2O4)F2]) bulk additive in the TTA-buried 1.67 eV top cell",
      "config": {"junctions": [{"eg_ev": 1.67, "ere": 0.0044, "absorbed_fraction": 0.93, "deg_dt_ev_per_k": 0.0}, {"material": "Si", "ere": 0.004, "absorbed_fraction": 0.99}], "reflectance": 0.02, "parasitic_absorption": 0.04, "r_s_ohm_cm2": 3.0, "r_sh_ohm_cm2": 3500, "conditions": {"mode": "STC"}},
      "cost_reasoning": "Chen et al., Energy Environ. Sci. 2026, 19, 5398-5410, DOI 10.1039/d6ee02285e: certified 34.28% at 1.001 cm2. A Voc/Jsc/FF split exists in the same-work CSPV abstract [unverified vs EES PDF]: 1.974 V, 20.14 mA/cm2, FF 86.22%, CBO 0.43->0.41 eV. Chen's control Voc is not available, so 1.974-1.95=+24 mV is a cross-stack upper bound. Scored effect: top ERE x2.0 (+17.8 mV), ere 0.0044 [hypothesis]; sensitivity ere 0.0022 (no gain) and 0.0056 (+24 mV). Cost: r_s stays 3.0 because the reported mechanism is better alignment and faster extraction (old +0.15 residue penalty contradicted it); the FF rise is not credited. Optics unchanged: dilute additive, and Chen Jsc 20.14 is not above S15 20.5, so no current gain is credited."
    },
    {
      "name": "Mobile-ion density reduction plus photoshunt-aware co-optimisation of bandgap, thickness and current mismatch",
      "config": {"junctions": [{"eg_ev": 1.67, "ere": 0.0022, "absorbed_fraction": 0.93, "deg_dt_ev_per_k": 0.0}, {"material": "Si", "ere": 0.004, "absorbed_fraction": 0.99}], "reflectance": 0.02, "parasitic_absorption": 0.04, "r_s_ohm_cm2": 3.0, "r_sh_ohm_cm2": 3500, "conditions": {"mode": "STC"}},
      "cost_reasoning": "NOT EXPRESSIBLE; report as NOT_TESTED, not as a tested 0 pp result. Mobile ions, Debye screening (20.6 nm at 1e17 vs 206 nm at 1e15 cm-3, eps_r=30, computed) and S20's bias-dependent photoshunt need drift-diffusion, which the world omits (BRIEF.md:26-28); r_sh (BRIEF.md:23) is a constant terminal shunt, not Rp,photo(V). Bandgap/thickness matching is expressible via eg_ev/absorbed_fraction, but without a photoshunt model the same sweep is equally available to the baseline and does not test this mechanism. Baseline config given per BRIEF.md:36."
    },
    {
      "name": "Br-rich halide-inverted surface skin (CsF-type) at the perovskite/C60 interface of the S15 stack",
      "config": {"junctions": [{"eg_ev": 1.67, "ere": 0.0066, "absorbed_fraction": 0.93, "deg_dt_ev_per_k": 0.0}, {"material": "Si", "ere": 0.004, "absorbed_fraction": 0.99}], "reflectance": 0.02, "parasitic_absorption": 0.04, "r_s_ohm_cm2": 3.0, "r_sh_ohm_cm2": 3500, "conditions": {"mode": "STC"}},
      "cost_reasoning": "Li et al., Angew. Chem. Int. Ed. 2025, DOI 10.1002/anie.202512989: 1.79 eV inverted single junction, not a Si tandem. Control 1.312 V / 17.65 mA/cm2 / FF 80.45% -> CsF 1.368 V / 17.87 / FF 85.44% (FF value disputed, ~84.3-84.7% in another read [unverified vs PDF]). The Br-rich skin lowers the valence band and improves extraction, so the old r_s +0.3 conduction-band-spike cost is opposite the source; r_s stays 3.0 and the FF rise is not credited. Effect: top ERE x3 (+28 mV), about half the +56 mV champion gain; transfer to a 1.67 eV TTA-buried Si tandem [unverified]. absorbed_fraction stays 0.93 because Li's Jsc rose, so a skin absorption cost is unsourced. Sensitivity: ere 0.0044 (x2) and 0.0194 (x8.8, full transfer)."
    },
    {
      "name": "Electron-permeable dipolar n-interlayer replacing most of the C60, under a plasma-free SnOx buffer (repaired #i56)",
      "config": {"junctions": [{"eg_ev": 1.67, "ere": 0.0010, "absorbed_fraction": 0.93, "deg_dt_ev_per_k": 0.0}, {"material": "Si", "ere": 0.004, "absorbed_fraction": 0.99}], "reflectance": 0.02, "parasitic_absorption": 0.029, "r_s_ohm_cm2": 3.1, "r_sh_ohm_cm2": 3500, "conditions": {"mode": "STC"}},
      "cost_reasoning": "Source: Huang et al., ACS Energy Lett. 2026, 11, 3250-3257, DOI 10.1021/acsenergylett.5c04082 (not Wang). Modelled as Huang's PMMA-protected 1 nm C60 analog; the designed dipolar n-molecule (dEc~0, dEv>0.5 eV) is [hypothesis] and not identified. Optics: Huang thinned the perovskite to rematch and measured tandem Jsc +0.24 (abstract) to +0.3 (average) mA/cm2 vs 10 nm C60, which is also S15's thickness. After rematching, the recovered blue light is shared by both subcells, so a broadband cut sized to raise both by ~+0.24 mA/cm2 matches the measured outcome: dJ/dp ~ 20.48/0.94 = 21.8 mA/cm2, so p 0.04->0.029 (hand estimate; world run must confirm dJsc <= +0.24). Reflectance stays 0.02: Huang reports negligible reflection change. Recombination: unprotected 1 nm C60 is -60 mV (ERE x0.097); PMMA recovers ~40 mV, leaving -20 mV (ERE x0.459), ere 0.0010. Series resistance: Huang reports higher Rs for thinner C60 without a value; r_s 3.0->3.1 [hypothesis magnitude, sourced direction]; IZO carries lateral current, so the old +0.8 is rejected. r_sh stays 3500 (old 2500 unsourced; terminal shunt). Sensitivity: ere 0.0022 / 0.00021; r_s 3.0 / 3.2; p 0.04 (no optical credit)."
    }
  ],
  "assumptions": [
    "Calibration target is S15 33.1% (BRIEF.md:6). Candidates are scored as delta vs the world's baseline output; a delta counts only if it exceeds the world's calibration error eps. Beating the class record requires delta > 1.48 pp + eps (Jia 34.58%), or > 2.4 pp + eps if Green v69 35.5% is accepted [unverified by leader].",
    "Hand arithmetic only, no world run: AM1.5G 23.45 mA/cm2 above 1.67 eV and 43.8 mA/cm2 above 1.12 eV, and radiative Voc 1.388 V (top) / 0.861 V (Si), are [unverified vs world spectrum]; kT/q = 25.69 mV at 298.15 K.",
    "Voc shifts map to ERE via dVoc = (kT/q) ln(ERE ratio) with ideality 1, applied to the top junction only; the world's internal mapping is [unverified].",
    "Top deg_dt_ev_per_k = 0.0 because the real (positive) perovskite coefficient is outside the allowed -0.002..0 range (BRIEF.md:21); no effect at STC.",
    "r_s = 3.0 ohm cm2 is a lumped stand-in for non-shunt FF loss. FF gains reported for candidates 1, 2 and 4 are not credited (conservative).",
    "Candidates are run one at a time, never combined. Candidate 3 is NOT_TESTED (not expressible, BRIEF.md:26-28).",
    "Candidate 5 is the PMMA-protected Huang analog with rematched optics (p 0.029). Huang's measured rematched tandem Jsc gain justifies the broadband proxy; the unrematched form is rejected.",
    "Chen's Voc/Jsc/FF come from a CSPV abstract [unverified vs EES PDF]. Jia SI Table 6 (+16 mV) was checked by one team member only.",
    "Line citations refer to the current try1/BRIEF.md; the critique at BRIEF.md:39 uses stale line numbers."
  ],
  "left_out": [
    "Drift-diffusion, transport barriers, mobile ions, Debye screening, bias-dependent photoshunt, photon recycling, luminescent coupling, Urbach tails, Auger/SRH temperature dependence, degradation and stability (BRIEF.md:26-28).",
    "Spectral parasitic absorption: the world has one broadband p for both subcells; candidate 5 uses a rematched-equivalent proxy.",
    "0.999 cm2 S15 aperture vs 1 cm2 designated area; certification cell temperature.",
    "Chen EES J-V tables (control vs additive); Li full-text FF/QFLS values; Jia SI Table 5 with-EDAI averages; any P/Si demonstration of the CsF skin; an identified dipolar n-type molecule; HTL201+TTA co-assembly data; Green v69 table entry checked by the leader."
  ]
}
```