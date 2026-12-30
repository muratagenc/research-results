# Team synthesis: audit of the S15 baseline and the five candidates

**Verdict: PROBLEM.** Nobody has run the world yet, so these configs should not be run until the fixes in the plan are made.

## 1. Done so far
- **No world runs and no file changes.** This is a text-only audit (`BRIEF.md:32`). This turn I read `BRIEF.md` (57 lines) to check the line citations below.
- **Baseline hand arithmetic.** sonnet, opus, haiku, gemini-carbon and grok each reproduced it independently.
  - Top-cell current: 23.45 × 0.98 × 0.96 × 0.93 = 20.52 mA/cm². Bottom-cell current: 20.48 mA/cm².
  - Voc: 1.231 + 0.719 = 1.950 V. FF0 is 0.8805; with the Rs/Rsh corrections, FF ≈ 0.830 and PCE ≈ 33.15%.
  - grok reports a `python3` hand model giving 20.517 / 20.483 mA/cm², 1.950 V and 33.15%. I did not see that output.
  - Both flux inputs (23.45 and 43.8 mA/cm²) are still [unverified] against the world's spectrum table.
- **ERE-to-Voc conversions.** ×3 → +28.2 mV, ×2.5 → +23.5 mV, ×2 → +17.8 mV. Several members checked these.
- **Literature checks:**
  - Jia et al., *Nature* 644:912 (2025), DOI 10.1038/s41586-025-09333-z: certified 34.58% on ~1 cm², Voc 2.001 V. opus and haiku checked this via PubMed 40623441 and pv-magazine. grok-4.6 says 2.001 V also appears in the primary paper.
  - Huang et al., *ACS Energy Lett.* 2026, 11, 3250, DOI 10.1021/acsenergylett.5c04082, is the real source for candidate 5. gemini, gemini-hydrogen, gemini-carbon, grok and grok-4.6 all identified it independently.
  - Li et al., *Angew. Chem.* 2025: FF rises from 80.45% to 85.44% (grok-4.6 and grok).

## 2. Established (solid support)
1. **The configs pass the schema.** All six use only allowed keys, and every value is in range (`BRIEF.md:13-22`). Checked by gemini-carbon and confirmed by my read of the file.
2. **The baseline is not the best certified device in its class.** The configs themselves cite two better certified results: 34.28% (`BRIEF.md:6`) and 34.58% (`BRIEF.md:10`). Jia 2025 was checked against PubMed. grok also cites Green et al., *Joule* efficiency tables v69, listing 35.5%; I have not checked that ([unverified]).
3. **Candidate 5's optics are wrong as modelled.**
   - C60 is a front absorber of roughly 400–550 nm light, so thinning it can only add top-cell current.
   - Lowering the broadband `parasitic_absorption` instead raises both subcells. Including the reflectance change, the tandem gain is +0.193 mA/cm², and all of it reaches the bottom-limited silicon cell. haiku, gemini-hydrogen and grok computed this; I recomputed 0.975 × 0.974 / (0.98 × 0.96) = 1.0094.
   - The cited "Wang et al." should be Huang et al. (5 members).
   - The reflectance +0.005 cost contradicts Huang's finding that reflection changes are negligible (grok-4.6, grok).
   - The "lost lateral transport in C60" reason for r_s +0.8 is physically wrong: the IZO layer carries lateral current (gemini-hydrogen).
4. **Candidate 3 is identical to the baseline** (`BRIEF.md:7` vs `:4`). It cannot produce a tested result.
5. **The briefs contain stale internal line citations.**
   - Candidate 3 cites `BRIEF.md:26-28` for what the world leaves out; the list is actually at `BRIEF.md:23-25`.
   - The assumptions cite `BRIEF.md:6` for the calibration target; that line is candidate 2.
   - I found these myself; they are minor but should be fixed.

## 3. Disputed

**A. Does the baseline criterion fail?**
- **OK side** (grok-4.6; gemini-hydrogen partly): `BRIEF.md:29` defines the target as S15 and says "no later specific certified tandem number in the pack supersedes [S15]".
- **PROBLEM side** (sonnet, opus, haiku, gemini, grok): the audited configs themselves cite 34.28% and 34.58% certified. Also, a world calibrated to 33.1% cannot fairly be scored against an absolute 34.58% gain floor (`BRIEF.md:10`).
- **Call: PROBLEM.** Keep S15 as the calibration anchor, because it is the only device with a full stack description and a full J-V split. Re-label it as the calibration point, and score candidates as a change versus baseline, compared against the Jia gap (+1.5 pp).

**B. The r_s costs of candidates 2 and 4.**
- **Keep them** (gemini-carbon): the costs are valid labelled hypotheses.
- **Remove them** (grok-4.6, grok, opus for candidate 4): both sources report FF going up.
  - For candidate 4, the Br-rich skin lowers the valence band, not the conduction band, and Li reports better extraction.
  - For candidate 2, the FF 86.22% figure comes only from a CSPV seminar abstract [unverified vs the EES PDF].
- **Call:** set r_s to 3.0 for both, with the stated reason: "the source shows FF rising; that rise is not credited (conservative)". This is a reasoned cost choice, not a cost left at zero without a reason.
- **What would settle it:** the J-V split and Rs values in the Chen EES PDF and in Li's supporting information.

**C. Candidate 1's r_s reason.**
- **Against:** grok says Jia reports lower Rs for HTL201 than for Me-4PACz [unverified by me]. gemini-hydrogen notes that TTA is already in the baseline.
- **Steelman for keeping it:** pairing HTL201 with TTA is a different packing problem from pairing Me-4PACz with TTA.
- **Call:** the reason is weak. Keep +0.2 only if it is restated as a [hypothesis] about co-assembly packing; otherwise use 3.0.
- **What would settle it:** Jia's Rs table.

**D. Candidate 3.**
- **"OK as a no-op"** (grok-4.6, gemini-carbon) vs **"not a valid scored candidate"** (5 members).
- **Call:** report it as *not expressible* and leave it out of scoring.

**E. Is r_sh = 3500 Ω·cm² unphysical?**
- **Yes** (gemini): it forces a 0.56 mA/cm² ohmic leak.
- **No** (grok, opus): it is a calibration lump.
- **Call:** not a PROBLEM by itself. It biases any candidate that moves r_sh, which is one more reason candidate 5 must not change r_sh.

**F. qwen's proposal** to add an `electrode_thickness_nm` key: rejected. The world refuses unknown keys (`BRIEF.md:13`), and the task forbids running commands. qwen's point about candidate 5's ERE is valid and matches grok and gemini-carbon.

## 4. Plan
1. **Candidate 5 (grok edits the config):**
   - Cite Huang 2026.
   - Set dp from Huang's tandem Jsc gain: 0.24 / 20.48 × 0.96 ≈ 0.011, so `parasitic_absorption` goes to 0.029. This holds only if +0.24 is a tandem gain at current matching; if it is top-only, the gain is 0.
   - Reflectance back to 0.02, r_sh back to 3500.
   - Decide between two versions: with PMMA protection (ERE unchanged), or without it (ERE × e^(−60/25.69) ≈ 0.0022 × 0.097 ≈ 0.00021).
   - Replace the lateral-transport reason for r_s with one from Huang's Rs trend.
   - **Success:** each parameter change traces to a Huang figure or a labelled hypothesis.
2. **Candidates 2 and 4:** r_s → 3.0 with the reason from §3B. Candidate 2 must also stop claiming that no Voc/Jsc/FF split exists.
3. **Candidate 1:** fetch Jia's Rs values. If HTL201 has lower Rs, use r_s 3.0.
4. **Candidate 3:** mark it not expressible. Optionally add a separate, clearly labelled `eg_ev`/`absorbed_fraction` current-matching sweep, not scored.
5. **Baseline:** re-label it as the calibration anchor and replace the absolute 34.58% floor with change-vs-baseline scoring. Fix the stale line citations from §2.5.
6. **Then do one world run of the baseline.** Success means 33.1 ± 0.3%; otherwise retune r_s only (`BRIEF.md:4`). The candidates run only after that.

## 5. Risks and unknowns
- The flux integrals are [unverified]; gemini-carbon estimates the effect at ±0.4 pp.
- Every ERE transfer factor (×3, ×2.5, ×2) is a [hypothesis]. Candidate 4's source is a 1.79 eV all-perovskite single junction, so the transfer to a silicon tandem is uncertain.
- r_s = 3.0 is tuned to hit the target, so the 0.15–0.3 Ω·cm² cost deltas fall within the fit's uncertainty.
- Whether Huang's +0.24 mA/cm² is a gain at current matching is [unverified]; the C60 conclusion depends on it.
- The Chen J-V split and the Green v69 35.5% are both [unverified].

## 6. Decisions defaulted (no lead input available)
- Baseline: S15 stays as the calibration anchor and gains are scored as change vs baseline. The 34.58% figure is reported as the class benchmark, not used as the world's gain floor.
- Candidate 3 is excluded from scoring.
- For candidate 5, the PMMA-protected variant is the default; the unprotected variant is a sensitivity run.

**Rule 2 (shared library):** nothing algorithmic was designed in this audit. The flux integration and the Green FF hand model could go into sharedlib, but only once they are actually implemented.

```json
{"verdict":"PROBLEM","problems":["Baseline S15 (Xu et al., Sci. Adv. 2026, DOI 10.1126/sciadv.aei2945, certified 33.1%) is not the best reported certified perovskite/Si 2T tandem: the configs themselves cite Jia et al., Nature 644:912 (2025), certified 34.58% (BRIEF.md:10), and Chen et al., EES 2026, DOI 10.1039/d6ee02285e, certified 34.28% (BRIEF.md:6); Green et al. efficiency tables v69 35.5% [unverified]. Keep S15 only as the calibration anchor and score candidates as change vs baseline; the absolute 34.58% gain floor is inconsistent with a world calibrated to 33.1%.","Candidate 1: r_s +0.2 is blamed on TTA diluting HTL201, but TTA is already in the S15 baseline and Jia et al. 2025 reportedly show lower series resistance for HTL201 than Me-4PACz [unverified]; the cost reason is weak and must be re-sourced or set to 3.0.","Candidate 2: top ERE x2.5 is an unsourced hypothesis; r_s +0.15 for insulating salt residue contradicts the reported mechanism (better band alignment and extraction, FF 86.22% in a same-work CSPV abstract [unverified vs EES PDF]); the config wrongly states that no Voc/Jsc/FF split exists.","Candidate 3 is identical to the baseline (BRIEF.md:7 vs :4), with zero cost and zero effect; it must be reported as not expressible in this world, not scored as a tested 0 pp result. Bandgap, thickness and current-matching co-optimisation could be expressed with eg_ev/absorbed_fraction. Its citation BRIEF.md:26-28 is stale; the world's omission list is at BRIEF.md:23-25.","Candidate 4: r_s +0.3 is justified by a conduction-band spike, but Br enrichment mainly lowers the valence band, and Li et al., Angew. Chem. 2025, DOI 10.1002/anie.202512989, report improved extraction (FF 80.45 to 85.44%, Voc 1.312 to 1.368 V) on a 1.79 eV all-perovskite single junction, not a Si tandem; the cost is opposite to the source.","Candidate 5 mis-cites 'Wang et al.'; the source is Huang et al., ACS Energy Lett. 2026, 11, 3250, DOI 10.1021/acsenergylett.5c04082.","Candidate 5 models a front-only C60 (400-550 nm) loss as a broadband parasitic_absorption cut 0.04 to 0.026, which also raises bottom-cell current (+0.193 mA/cm2 tandem gain including reflectance, all in the bottom-limited Si cell); a top-only gain gives ~0 tandem gain on this bottom-limited baseline unless the perovskite is thinned to re-match currents.","Candidate 5 costs lack a physical basis: reflectance +0.005 contradicts Huang's negligible reflection change; r_s +0.8 cites lost lateral transport in C60 although the IZO TCO carries lateral current; r_sh 3500 to 2500 is unsourced and acts as a terminal shunt across the whole tandem.","Candidate 5 leaves top ERE at 0.0022 although Huang report an average -60 mV Voc loss for 1 nm C60 without PMMA protection; the interface replacement changes recombination and must be costed (or the PMMA-protected variant stated explicitly).","Assumptions list cites BRIEF.md:6 for the calibration target, but that line is candidate 2; internal line citations are stale."]}
```