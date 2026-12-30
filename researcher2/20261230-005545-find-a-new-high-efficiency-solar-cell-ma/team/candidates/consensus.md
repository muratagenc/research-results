# Team synthesis: senior reviewer and moderator ([opus])

**Scope:** In this round I read `BRIEF.md` and `steps/search.json` and ran two web searches. I created no files, edited nothing, and ran no simulations.

## 1. Done so far

- **No simulations have been run.** No candidate has been run in ai-simworld. Every gain figure below is a hypothesis.
- **The S28 abstract is checked.** `steps/search.json:486-491` describes an undoped SnOx front electrode, made by reactive plasma deposition, on a double-side-textured SHJ cell, giving **30.12 %**. This confirms [grok]'s correction. [gemini-carbon] had attributed 33.06 % / 32.28 % to [S28], and that is wrong.
- **The pack's best result is 33.1 % certified (33.3 % in-lab)** (`BRIEF.md:6`, `BRIEF.md:38`). The brief itself notes that its area and temperature protocol is [unverified] (`BRIEF.md:6`).
- **I checked the arithmetic myself:**
  - S15 J–V from [grok]: 1.95 V × 20.5 mA/cm² × 0.833 = **33.30 %**. This matches the in-lab value.
  - LONGi figures from [grok]: 1.995 × 20.91 × 0.853 = **35.58 %**. This is consistent with the claimed 35.5 %, but it only shows the numbers agree with each other. It does not confirm the record.
  - Debye length at εr = 30, 298 K: **20.6 nm** for N_ion = 1e17 cm⁻³ and **206 nm** for 1e15 cm⁻³. I recomputed this with SI constants and it matches [gemini-carbon].
  - Thin-silicon Voc in the Auger limit: Δn ∝ W^(−1/3), so ΔVoc = 2·(25.68 mV)·ln(3^(1/3)) = **+18.8 mV**. This matches [gemini-carbon].
- **The class record is above the project's baseline (checked on the web, outside the pack):**
  - HTL201 (LONGi, *Nature* 644, 912–919, 2025): **certified 34.58 % on 1 cm², Voc 2.001 V**. Confirmed via PubMed 40623441 and pv-magazine. The pv-magazine article also mentions a 34.85 % record.
  - pv-magazine's coverage of Efficiency Tables version 68 reports LONGi at **35.2 % on 1 cm²**. That excerpt does not say outright that the device is a tandem.
  - [grok]'s figure of 35.5 % from version 69 is **[unverified by me]**.

## 2. Established (with the support and who checked it)

| Claim | Support | Checked by |
|---|---|---|
| #i4 (SnOx in place of ITO) is already reported, so it is not new | `steps/search.json:491` | [gemini-carbon], [grok], [opus] |
| #i65's wording "thinning suppresses Auger" is wrong. At fixed J_ph the total Auger current is unchanged and Δn rises, giving about +19 mV in the Si subcell. That gain is real, but losing 0.8–1.5 mA/cm² of near-infrared current [hypothesis] probably outweighs it in a bottom-limited stack | recomputed above | [gemini-carbon], [opus]. **Correction to [qwen]:** "thinning increases Auger loss" mixes up two things. At open circuit, recombination equals generation, so a thinner cell gives *higher* Voc. The net loss comes from Jsc. |
| #i64's matched current of 21.1–21.4 mA/cm² is not credible | It needs about 96–98 % of the photon budget above 1.12 eV (about 43.7 mA/cm²), and it exceeds the 20.91 mA/cm² record current [record value unverified] | [gemini-carbon], [grok] |
| A wide-gap 2D cap under the ETL (#i56 as written) can block electrons | Basic band-alignment physics | [gemini-carbon], [grok] |
| S15's baseline already uses about 1 cm² (0.999 cm² aperture) | [grok] cites the S15 methods section; I have not seen the PDF [unverified] | [grok]. This means [qwen]'s proposed extra "1 cm² area penalty" would count the penalty twice. |
| The class bar is at least 34.58 % (peer-reviewed, certified, 1 cm²) | Nature 2025, as above | [grok], [opus] |

## 3. Disputed

1. **Which baseline to beat.**
   - [grok] says the project metric stays 33.1 % and the class bar is 35.5 %.
   - The research goal reads "beat today's best… for its class", and commit `55f673c` requires "the newest certified record". On that reading, the target should be **at least 34.58 % (verified)**, probably 35.2–35.5 %.
   - The strongest case for keeping 33.1 %: it is the only record in the pack that ai-simworld can be calibrated against with known J–V.
   - **Moderator's call:** calibrate the twin on S15 (33.1 %), but report each candidate against *both* 33.1 % and 34.58 %. A candidate only "beats the class" if it clears 34.58 % plus the world's calibration error.
2. **Mobile-ion density as a photoshunt lever.**
   - [gemini-carbon] and [grok] both back it.
   - The weak point: N_ion = 1e17 cm⁻³ is [unverified] in [S12]. The Debye argument is also a heuristic, because full screening also depends on the built-in voltage compared with how much ionic charge is available.
   - **What settles it:** whether FF and R_p,photo actually change when N_ion is swept in ai-simworld.
3. **Removing C60.**
   - [gemini-carbon] proposes a C60-free dipolar n-SAM.
   - [qwen] proposes a graded MgF2/SnOx ETL about 350 nm thick. **I reject that thickness.** MgF2 is an insulator, so a 350 nm layer would block electrons. Sub-nm MgFx interlayers between perovskite and C60 are already published (Liu, De Wolf et al., *Science* 2022 [unverified, from memory]), so that variant is not new either.
4. **[qwen]'s candidates.**
   - The ">1.8 eV + methionine" candidate is a poor fit for a 2T cell on silicon: [S2] targets perovskite/organic tandems, and the S15 top cell is about 1.67 eV.
   - "Optimized TTA" is simply [S15].
   - I drop both.

## 4. Plan (one pass; each step is small)

1. **[opus] Calibrate.** Build an S15 twin in ai-simworld locked to 1.95 V / 20.5 mA/cm² / FF 83.3 %, at 1 cm², AM1.5G, 298 K. Record the calibration error. That error sets the minimum gain a candidate must show to count.
2. **[opus] Score each candidate alone, before any stacking:**
   - HTL201:TTA SAM: vary hole surface recombination velocity and contact resistance.
   - Oxalatoborate additive: vary bulk lifetime τ and the perovskite/C60 band offset.
   - N_ion sweep from 1e17 to 1e15 cm⁻³, crossed with top-minus-bottom ΔJsc from 0 to −1 mA/cm², at two transport-layer mobilities.
   - CsF graded skin.
   - Dipolar n-interlayer.
   
   Success means a gain above the calibration-error floor, with Voc, FF and Jsc reported separately.
3. **[opus]** Run a 2×2 factorial on the top two arms and report how far their gains add up.
4. **Re-optimise last:** sweep Eg from 1.63 to 1.70 eV and absorber thickness from 400 to 700 nm on the best stack. This is the merged #i47 + #i50 + #i49 method.
5. **[grok], [gemini-carbon] Novelty check:** run narrow term-pair searches for "HTL201 TTA", "oxalatoborate perovskite silicon tandem", and "CsF halide inversion perovskite silicon".
6. **Rule 2 (shared library):** the factorial sweep with a calibration-error floor is not tied to this project's domain, so it is a sharedlib candidate. Whether to move it there is a decision for the person who builds it.

## 5. Risks and unknowns

- **Unverified sources:**
  - The oxalatoborate 34.28 % result (Chen et al., EES 2026, DOI 10.1039/d6ee02285e) comes only from [grok]. I have not verified it.
  - The CsF result (anie.202512989) and the DCl result (s41467-025-63720-8) are also unverified.
- **Stacking may not get there:** no single candidate is likely to add the +1.5 to +2.5 percentage points needed to pass 34.58–35.5 %. Only a stack of several could.
- **Molecule transfer:** HTL201 was shown on IZO without NiOx. Its co-assembly with TTA could compete for binding sites [hypothesis].
- **The simulator:** ai-simworld may not model photoshunt or ion screening faithfully. If it does not, candidates 3 to 5 cannot be tested in it.

## 6. Questions for Lead (with the assumption taken, so work can proceed)

- **Which baseline is the official metric, 33.1 % or the newest certified record?** Assumption taken: report against both; class success requires beating 34.58 %.
- **May candidates rest on literature outside the pack?** Assumption taken: yes, cited and labelled.

## Sources

- [PubMed 40623441 – HTL201 tandem, Nature 2025](https://pubmed.ncbi.nlm.nih.gov/40623441/)
- [pv-magazine: Longi 34.58 %](https://www.pv-magazine-australia.com/2025/07/10/longi-unveils-34-58-efficient-tandem-perovskite-silicon-cell)
- [pv-magazine: efficiency tables update (35.2 %)](https://www.pv-magazine.com/2026/06/08/all-solar-cell-efficiencies-at-a-glance-updated-7/)
- [IDEAS/RePEc record of Nature s41586-025-09333-z](https://ideas.repec.org/a/nat/nature/v644y2025i8078d10.1038_s41586-025-09333-z.html)

```json
{
  "candidates": [
    {
      "name": "HTL201:TTA co-assembled hole-selective SAM on the S15 textured SHJ tandem",
      "mechanism": "HTL201 is an asymmetric carbazole SAM (Nature 644, 912-919, 2025; not in pack; checked via PubMed 40623441). It improves TCO coverage and gave certified 34.58% at 1 cm2 with Voc 2.001 V. S15 uses noncoplanar TTA with Me-4PACz to stop aggregation and reaches 1.95 V. Replacing Me-4PACz with HTL201 in the TTA co-assembly targets coverage and aggregation together. The aim is to combine HTL201-level Voc with S15's buried-interface stability. To our knowledge this has not been reported [novelty unverified].",
      "expected_gain": "[hypothesis] +0.5 to +1.4 % abs vs 33.1% (pack baseline), mostly from Voc of +30 to +50 mV. Reaching or beating the verified class record of 34.58% needs the upper end. The lower end applies if the two molecules compete for anchoring sites and raise contact resistance. Transfer from IZO to the S15 NiOx/TCO stack is [unverified].",
      "test": "In ai-simworld, calibrate an S15 twin (1.95 V, 20.5 mA cm-2, FF 83.3%, 1 cm2, AM1.5G, 298 K) and record the calibration error. Compare four SAMs: Me-4PACz only, TTA:Me 3:1, HTL201 only, and HTL201:TTA 3:1. Model each as a change in hole surface recombination velocity and buried contact resistance, with the 1.67 eV absorber fixed. Count a gain only if it exceeds the calibration error. Report against both 33.1% and 34.58%.",
      "key_terms": ["HTL201 TTA co-assembly", "asymmetric self-assembled monolayer perovskite silicon tandem", "noncoplanar multidentate SAM co-assembly", "textured TCO SAM coverage Voc"],
      "sources": ["S15", "S7", "S20"]
    },
    {
      "name": "Oxalatoborate (Na[B(C2O4)F2]) bulk additive in the TTA-buried 1.67 eV top cell",
      "mechanism": "[grok] reports Chen et al. (EES 2026, DOI 10.1039/d6ee02285e; not in pack; [unverified] by the moderator): certified 34.28% at 1.001 cm2, from slower WBG crystallization, more uniform halides, and better perovskite/C60 alignment. TTA in S15 fixes only the buried side. The additive acts on the bulk and the C60 side, which TTA does not reach. Score it separately from KOCN [S4], a different bulk lever.",
      "expected_gain": "[hypothesis] +0.4 to +1.2 % abs vs 33.1%. The upper end assumes the reported result transfers fully. The gain would reverse if the additive raises Urbach energy or disturbs TTA wetting. On its own it is unlikely to beat 34.58%.",
      "test": "On the calibrated S15 twin, vary bulk SRH lifetime (x1 to x5) and the perovskite/C60 conduction-band offset (+/-50-100 meV). Score this arm and a KOCN-only arm separately, then run a 2x2 factorial with the HTL201:TTA arm.",
      "key_terms": ["oxalatoborate perovskite additive", "Na[B(C2O4)F2] wide-bandgap perovskite", "perovskite silicon tandem bulk additive C60 alignment", "crystallization halide homogeneity WBG tandem"],
      "sources": ["S15", "S4", "S13", "S6"]
    },
    {
      "name": "Mobile-ion density reduction plus photoshunt-aware co-optimisation of bandgap, thickness and current mismatch",
      "mechanism": "S20 traces the photoshunt to extraction competing with recombination, set by the transport layers and the electric field. S12 names ion migration as the main metastability. S1, S4 and S8 report suppressed ion migration or ionic losses. Fewer mobile ions means a longer Debye screening length (20.6 nm at 1e17 vs 206 nm at 1e15 cm-3, for an assumed epsilon_r=30 at 298 K; computed). That keeps a drift field in the bulk at the maximum power point and raises R_p,photo. S20 says a smaller photoshunt lets the cell run closer to current matching, so bandgap, thickness and mismatch are re-optimised afterwards (merges #i47, #i50, #i49 and #i2).",
      "expected_gain": "[hypothesis] +0.3 to +0.9 % abs vs 33.1% from fill factor plus a small Jsc recovery. The re-optimisation adds +0.2 to +0.5 on top. The S15 ion density is [unverified]. If FF and R_p,photo stay flat as N_ion is swept, the idea is falsified.",
      "test": "Drift-diffusion with mobile ions on the S15 twin. Sweep N_ion over 1e17, 1e16 and 1e15 cm-3 at two transport-layer mobilities. Then sweep top-minus-bottom Jsc from 0 to -1 mA cm-2, Eg from 1.63 to 1.70 eV, and thickness from 400 to 700 nm. Report PCE, FF and R_p,photo at 1 cm2.",
      "key_terms": ["photoshunt perovskite silicon tandem", "mobile ion Debye screening perovskite fill factor", "current mismatch bottom-cell-limited tandem", "ion migration wide-bandgap tandem"],
      "sources": ["S20", "S12", "S1", "S4", "S8", "S15"]
    },
    {
      "name": "Br-rich halide-inverted surface skin (CsF-type) at the perovskite/C60 interface of the S15 stack",
      "mechanism": "S6 shows that uneven halide distribution causes Voc loss. [grok] cites an all-perovskite study (Angew. Chem. 2025, DOI 10.1002/anie.202512989; [unverified]) in which a CsF treatment turns an I-rich WBG surface into a Br-rich skin and raises QFLS at C60. A slightly wider-gap n-side skin also deepens the hole barrier that S14 and S20 identify as necessary for FF. Using it on a perovskite/silicon tandem with a TTA buried interface is not reported in the pack.",
      "expected_gain": "[hypothesis] +20 to +50 mV tandem Voc, about +0.3 to +0.8 % abs vs 33.1%. The gain would reverse if the gradient segregates under 1 sun [S13] or if the existing top-surface treatment already removes the I-rich skin.",
      "test": "1D drift-diffusion with Eg rising 40-80 meV over the last 20-40 nm at the C60 side, compared with a flat 1.67 eV twin. Run with ion mobility set to zero and to a finite value. Report QFLS, R_p,photo and PCE at 1 cm2.",
      "key_terms": ["surface halide inversion wide-bandgap perovskite", "CsF bromide-rich surface perovskite C60", "graded bandgap n-side perovskite silicon tandem", "iodide-rich surface Voc loss"],
      "sources": ["S6", "S14", "S20", "S13", "S15"]
    },
    {
      "name": "Electron-permeable dipolar n-interlayer replacing most of the C60, under a plasma-free SnOx buffer (repaired #i56)",
      "mechanism": "C60 absorbs blue light parasitically and the perovskite/C60 interface is lossy. A sub-1.5 nm dipolar n-type molecular layer with Delta E_C close to 0 and Delta E_V above 0.5 eV would keep electron extraction and the hole barrier (S14, S20) while cutting C60 absorption. A thermal-ALD SnOx buffer then replaces the damaging sputtered stack [S28]. This is a repaired version of #i56: the 2D wide-gap cap blocked electrons. The 350 nm MgF2 variant is rejected as insulating, and sub-nm MgFx interlayers are already published [unverified, from memory].",
      "expected_gain": "[hypothesis] +0.4 to +1.0 % abs vs 33.1% from Jsc in the blue and Voc at the top interface. Confidence is low: ALD on the perovskite may cause damage, and no molecule with these band offsets has been identified.",
      "test": "Transfer-matrix optics plus drift-diffusion on the S15 twin with C60 at 10, 5 and 0 nm. Add an interlayer with Delta E_C in [-0.1, +0.2] eV, Delta E_V in [0.3, 0.8] eV and electron-contact SRV in [10, 1000] cm/s. Report the PCE map and the region where the gain beats the calibration error.",
      "key_terms": ["C60-free perovskite silicon tandem", "dipolar n-type self-assembled monolayer electron contact", "ALD SnOx perovskite buffer without C60", "electron-selective interlayer hole barrier wide-bandgap"],
      "sources": ["S14", "S15", "S20", "S28", "S4"]
    }
  ]
}
```