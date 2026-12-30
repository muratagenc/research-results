# Research report: Find a new high-efficiency solar cell material or device structure, based on the latest published research (2023-2026), that could beat today's best reported power conversion efficiency for its class; test the candidates in the ai-simworld simulated solar-cell world.

> Abstract-level literature review (full papers were not read). Model results are results of a simplified model, not physical measurements.

## Plan
- Metric: Power conversion efficiency (PCE) at maximum power under AM1.5G (1000 W/m²), 298 K, for a 1 cm² designated-area monolithic perovskite-silicon tandem cell (%, higher is better)
- Queries: Solar cell efficiency tables Version 68 Joule 2026; perovskite silicon tandem solar cell record efficiency 2025 2026; triple-junction perovskite silicon tandem passivation 2025 2026; all-perovskite tandem wide bandgap voltage loss 2025 2026; perovskite tandem optical constants external radiative efficiency; perovskite silicon tandem interface defect density 2024 2026
- Test idea: Using pure-Python complex transfer-matrix optics over an embedded ASTM G173-03 AM1.5G spectrum coupled to a multi-junction non-ideal diode solver (incorporating published layer n/k spectra, external radiative efficiency, Auger recombination, and series resistance), compute J-V curves and 1-sun PCE. Validate the solver against the certified 2025-2026 tandem record before comparing candidate architectures and bandgap/passivation stacks.

## Sources (40)
- [S1] Lattice confinement driven phase stabilization in ultralow-voltage-loss wide-bandgap perovskites for durable perovskite–organic tandem photovoltaics (2027). https://doi.org/10.1039/d6ee07053a
- [S2] Crystallization modulation for wide-bandgap perovskites with universal defect passivation toward efficient perovskite/organic tandem photovoltaics (2026). https://doi.org/10.1038/s41467-025-68125-1
- [S3] Inhibition of Lead Toxicity of Perovskite Solar Cells (2026). https://doi.org/10.1002/aenm.202505840
- [S4] Potassium Cyanate Stabilizes Lattice and Promotes Preferred Orientation for 1.67‐eV Wide‐Bandgap Perovskite and Perovskite/Silicon Tandems (2026). https://doi.org/10.1002/adma.202519976
- [S5] Balancing Efficiency, Stability, Scalability, and Sustainability in Hybrid Perovskite Solar Cells: A Comprehensive Review (2026). https://doi.org/10.1021/acsomega.5c09561
- [S6] Enhancing halide ion homogeneity in blade-coated wide-bandgap perovskite for perovskite-organic tandem solar cells (2026). https://doi.org/10.1126/sciadv.aed2200
- [S7] TOPCon-based bottom cells for perovskite/silicon tandem solar cells (2026). https://doi.org/10.1016/j.joule.2026.102396
- [S8] Stable perovskite–organic tandem solar cells enabled by chloride-doped evaporated wide-bandgap perovskites (2026). https://doi.org/10.1039/d5ee04477d
- [S9] Key Challenges for Commercializing Perovskite–Silicon Tandem Solar Cells (2026). https://doi.org/10.1002/cey2.70241
- [S10] Bandgap Tunable Two-Step Vapor-Deposited Perovskite Absorbers for Perovskite-Silicon Tandem Solar Cells (2026). https://doi.org/10.1021/acsenergylett.6c00156
- [S11] The Reemergence of Selenium Solar Cells (2026). https://doi.org/10.1103/fj44-cfgl
- [S12] Industrial Production of Perovskite–Silicon Tandem Solar Cells: The Characterization Challenge (2026). https://doi.org/10.1002/solr.202500766
- [S13] Unraveling bulk degradation mechanisms of wide-bandgap perovskite absorbers for tandem applications (2026). https://doi.org/10.1039/d5el00199d
- [S14] Device Simulation Analysis of the Perovskite/Perovskite/Silicon Triple Junction Solar Cell Structure (2026). https://doi.org/10.1002/solr.202500842
- [S15] Noncoplanar multidentate contacts reinforce buried interface for perovskite/silicon tandem solar cells (2026). https://doi.org/10.1126/sciadv.aei2945
- [S16] Emerging inorganic solar cell efficiency tables (version 3) (2026). https://doi.org/10.1088/2515-7655/ae862a
- [S17] Random textured interfaces for efficiency enhancement of perovskite solar cells (2026). https://doi.org/10.1016/j.rinp.2026.108707
- [S18] Crystallization Modulation and Halide Segregation Suppression in Wide‐Bandgap Perovskite for Efficient All‐Perovskite Tandem Solar Cells (2026). https://doi.org/10.1002/smll.202510652
- [S19] Enhancing perovskite solar cells efficiency via dual surface passivation (2026). https://doi.org/10.1371/journal.pone.0351439
- [S20] Characterizing Fill Factor Limitations in Perovskite‐Silicon Tandem Solar Cells (2026). https://doi.org/10.1002/aenm.71802
- [S21] Numerical simulation of perovskite/perovskite/silicon triple-junction solar cells (2026). https://doi.org/10.6094/unifr/284476
- [S22] One Year of Outdoor Performance of Perovskite/Perovskite/Silicon Triple‐Junction Solar Cell (2026). https://doi.org/10.1002/solr.70390
- [S23] Chloride‐Substituted Perovskite Enables Thick Middle Cell for Perovskite/Perovskite/Silicon Triple‐Junction Solar Cells (2026). https://doi.org/10.1002/solr.70410
- [S24] Silicon Solar Cell Design for >30% Efficiency via Singlet Fission (2026). https://doi.org/10.48550/arxiv.2609.10979
- [S25] Modeling key characteristics of high-efficiency gallium arsenide solar cells (2026). https://doi.org/10.1016/j.seja.2026.100166
- [S26] Module integration of perovskite/silicon tandem solar cells (2026). https://doi.org/10.15488/23274
- [S27] Interface passivation and stability in perovskite–silicon tandem solar cells (2026). https://doi.org/10.33545/26647575.2026.v8.i1e.91841
- [S28] SnOx as a Transparent Electrode for Perovskite/Silicon Tandem Solar Cells (2026). https://doi.org/10.34133/energymatadv.0384
- [S29] Perovskites: One Material, Two Revolutions — Solar Energy and Radiation Detection (2026). https://doi.org/10.5281/zenodo.20751881
- [S30] Perovskite and Perovskite/Silicon Tandem Solar Cells: A Short Communication on Vacuum-Based Deposition and Recent Progress (2020–2026) (2026). https://doi.org/10.64388/irev9i12-1719695
- [S31] Perovskite/silicon tandem solar modules for automotive photovoltaics (2026). https://doi.org/10.1038/s41586-026-11296-8
- [S32] Ultra-lightweight Flexible Perovskite–Perovskite–Organic Triple-Junction Tandem Solar Cells (2026). https://doi.org/10.26434/chemrxiv.15010188/v1
- [S33] Development of perovskite subcells for silicon-based dual- and triple-junction solar cells (2026). https://doi.org/10.6094/unifr/286899
- [S34] Supramolecular Stabilization of Wide‐Bandgap Perovskites Enables Durable Perovskite‐Organic Tandem Solar Cells (2026). https://doi.org/10.1002/adma.75558
- [S35] Homogenizing Halide Distribution in Triple‐Halide Wide‑Bandgap Perovskite Colloids for Efficient All‑Perovskite Tandem Photovoltaics (2026). https://doi.org/10.1002/adma.75943
- [S36] Wide-bandgap perovskite with homogeneous crystallization and suppressed halogen segregation for efficient perovskite-organic tandem solar cells (2026). https://doi.org/10.1038/s41467-026-78267-5
- [S37] Application of Stable and Efficient Wide bandgap Perovskite on Perovskite/Si Tandem Solar Cells (2026). https://doi.org/10.25911/aa10-ek86
- [S38] Terahertz Time-Domain Spectroscopy as a Universal Defect Fingerprinting Tool for Organic Halide Perovskite Solar Cells (2026). http://arxiv.org/abs/2607.15538v1
- [S39] Suppressing non-radiative recombination for efficient and stable perovskite solar cells (2025). https://doi.org/10.1039/d4ee02917h
- [S40] Enhancing Photovoltaically Preferred Orientation in Wide‐Bandgap Perovskite for Efficient All‐Perovskite Tandem Solar Cells (2025). https://doi.org/10.1002/adma.202412943

## State of the art (team, checked by code)
- Best reported: **33.1 %** by Inverted ~1.67 eV WBG perovskite/silicon 2T tandem with noncoplanar multidentate TTA co-assembled with Me-4PACz at the buried SAM/perovskite interface (Science Advances 2026). In-lab champion 33.3%; independently certified 33.1%. Reviews mention certified PSTSCs approaching ~35% without a named device, area, or exact number [S9]; [S20] says approaching 35% without certification language. Neither those reviews nor [S15] state 1 cm² designated area or AM1.5G/298 K [unverified vs metric protocol]. No later specific certified tandem number in the pack supersedes [S15]. ['S15']
- Baseline verified in the cited abstracts: yes
- Highest specific independently confirmed monolithic perovskite/silicon tandem PCE in the pack: 33.3% in-lab, certified 33.1% [S15]. ['S15']
- Field reviews: certified PSTSC PCEs approaching approximately 35% [S9]; monolithic perovskite-silicon tandems approaching 35% without certification language in-sentence [S20]. Not a named device or exact certified value. ['S9', 'S20']
- KOCN in 1.67 eV WBG perovskite: single-junction 23.60% (Voc 1.263 V, FF 84.39%) and 31.10% two-terminal PSTSC; not stated certified [S4]. ['S4']
- Two-step thermal evaporation–close-space sublimation perovskite-silicon tandems: stabilized efficiencies >29% [S10]. ['S10']
- Out-of-class (not perovskite-silicon 2T): rigid perovskite/organic 26.0% and flexible 22.1% [S2]; perovskite-organic 26.3% (certified 25.6%) [S6]; all-perovskite 2T 28.63% [S18]. ['S2', 'S6', 'S18']
- WBG single-junctions in-pack: 23.7% at ~1.67 eV [S15]; 20.4% at 1.83 eV [S2]; 20.75% at 1.77 eV [S18]; 18.9% with Voc 1.41 V [S6]. Hybrid single-junction PSCs above 27% [S5]; dual-cation passivation 25.11% (Voc 1.23 V) [S19]. ['S15', 'S2', 'S18', 'S6', 'S5', 'S19']
- Certified TOPCon-based perovskite/silicon tandems still lag SHJ-based tandems; no numeric record given [S7]. Triple-junction sources [S14][S21][S22][S23] provide no PCE numbers in the supplied abstracts. ['S7', 'S14', 'S21', 'S22', 'S23']
- Numbers not found in the cited abstracts: claims[4]: 2 not found in S2, S6, S18; claims[4]: 2 not found in S2, S6, S18

## Every idea the team brainstormed (12, ranked by member votes)
1. Joint sweep of top-cell bandgap × thickness × photoshunt (score 3.875; by opus)
2. TTA + KOCN combined stack. Put the KOCN bulk additive from [S4] into the 1.67 eV absorber and keep the TTA/Me‑4PACz buried interface from [S15]. The bulk additive cuts recombination inside the absorber (bulk SRH), while TTA fixes the buried interface. Because the two act on different loss channels, the voltage and fill-factor gains could add up. [hypothesis] +0.3 (score 3.833; by opus, haiku, sonnet, grok-4.6, grok)
3. Lower the photoshunt and shift slightly toward current matching. Make the top-cell transport layers thinner or more conductive (e.g., a thinner C60/SnOx ETL) so carriers are extracted faster than they recombine. [S20] says photoshunt losses are what push designs to be slightly bottom-cell-limited. With less photoshunt, the cell can be tuned about 0.3 (score 3.667; by opus, grok-4.6, sonnet, grok)
4. Front grid and TCO co-design for exactly 1 cm² (score 3.583; by opus)
5. C60-free monolithic tandem with wide-bandgap 2D dipole and thermal ALD-SnOx (score 3.583; by gemini)
6. Current-mismatch sweep as the main design variable (score 3.524; by sonnet)
7. Cl-substituted thick Br-lean ~1.63 eV top cell on quasi-sinusoidal SnOx-interfaced silicon (score 3.417; by gemini-carbon)
8. Thin quasi-sinusoidal textured top-cell interfaces. Shape the TCO/SAM/perovskite interfaces in the top cell with the morphology [S17] found to give the best optical (score 3.389; by opus, grok, grok-4.6)
9. Use SnOx in place of ITO as the front/recombination electrode on an SHJ bottom cell, plus a second anti-reflection layer. A sputter-free or low-damage SnOx front contact absorbs less light in the near-infrared and the blue. That adds bottom-cell current where the cell is already current-limited (see [S20]). [hypothesis] +0.3 (score 3.375; by opus)
10. Bulk-plus-interface-plus-contact "three-site" ordering test (score 3.292; by sonnet)
11. Graded-index ARC plus SnOx front stack (score 3.095; by sonnet)
12. Auger-compressed thin 60 (score 3.048; by gemini-carbon)

## Candidates (team; ranked)
1. **HTL201:TTA co-assembled hole-selective SAM on the S15 textured SHJ tandem**: HTL201 is an asymmetric carbazole SAM (Nature 644, 912-919, 2025; not in pack; checked via PubMed 40623441). It improves TCO coverage and gave certified 34.58% at 1 cm2 with Voc 2.001 V. S15 uses noncoplanar TTA with Me-4PACz to stop aggregation and reaches 1.95 V. Replacing Me-4PACz with HTL201 in the TTA co-assembly targets coverage and aggregation together. The aim is to combine HTL201-level Voc with S15's buried-interface stability. To our knowledge this has not been reported [novelty unverified]. Expected gain: [hypothesis] +0.5 to +1.4 % abs vs 33.1% (pack baseline), mostly from Voc of +30 to +50 mV. Reaching or beating the verified class record of 34.58% needs the upper end. The lower end applies if the two molecules compete for anchoring sites and raise contact resistance. Transfer from IZO to the S15 NiOx/TCO stack is [unverified]. ['S15', 'S7', 'S20']
2. **Oxalatoborate (Na[B(C2O4)F2]) bulk additive in the TTA-buried 1.67 eV top cell**: [grok] reports Chen et al. (EES 2026, DOI 10.1039/d6ee02285e; not in pack; [unverified] by the moderator): certified 34.28% at 1.001 cm2, from slower WBG crystallization, more uniform halides, and better perovskite/C60 alignment. TTA in S15 fixes only the buried side. The additive acts on the bulk and the C60 side, which TTA does not reach. Score it separately from KOCN [S4], a different bulk lever. Expected gain: [hypothesis] +0.4 to +1.2 % abs vs 33.1%. The upper end assumes the reported result transfers fully. The gain would reverse if the additive raises Urbach energy or disturbs TTA wetting. On its own it is unlikely to beat 34.58%. ['S15', 'S4', 'S13', 'S6']
3. **Mobile-ion density reduction plus photoshunt-aware co-optimisation of bandgap, thickness and current mismatch**: S20 traces the photoshunt to extraction competing with recombination, set by the transport layers and the electric field. S12 names ion migration as the main metastability. S1, S4 and S8 report suppressed ion migration or ionic losses. Fewer mobile ions means a longer Debye screening length (20.6 nm at 1e17 vs 206 nm at 1e15 cm-3, for an assumed epsilon_r=30 at 298 K; computed). That keeps a drift field in the bulk at the maximum power point and raises R_p,photo. S20 says a smaller photoshunt lets the cell run closer to current matching, so bandgap, thickness and mismatch are re-optimised afterwards (merges #i47, #i50, #i49 and #i2). Expected gain: [hypothesis] +0.3 to +0.9 % abs vs 33.1% from fill factor plus a small Jsc recovery. The re-optimisation adds +0.2 to +0.5 on top. The S15 ion density is [unverified]. If FF and R_p,photo stay flat as N_ion is swept, the idea is falsified. ['S20', 'S12', 'S1', 'S4', 'S8', 'S15']
4. **Br-rich halide-inverted surface skin (CsF-type) at the perovskite/C60 interface of the S15 stack**: S6 shows that uneven halide distribution causes Voc loss. [grok] cites an all-perovskite study (Angew. Chem. 2025, DOI 10.1002/anie.202512989; [unverified]) in which a CsF treatment turns an I-rich WBG surface into a Br-rich skin and raises QFLS at C60. A slightly wider-gap n-side skin also deepens the hole barrier that S14 and S20 identify as necessary for FF. Using it on a perovskite/silicon tandem with a TTA buried interface is not reported in the pack. Expected gain: [hypothesis] +20 to +50 mV tandem Voc, about +0.3 to +0.8 % abs vs 33.1%. The gain would reverse if the gradient segregates under 1 sun [S13] or if the existing top-surface treatment already removes the I-rich skin. ['S6', 'S14', 'S20', 'S13', 'S15']
5. **Electron-permeable dipolar n-interlayer replacing most of the C60, under a plasma-free SnOx buffer (repaired #i56)**: C60 absorbs blue light parasitically and the perovskite/C60 interface is lossy. A sub-1.5 nm dipolar n-type molecular layer with Delta E_C close to 0 and Delta E_V above 0.5 eV would keep electron extraction and the hole barrier (S14, S20) while cutting C60 absorption. A thermal-ALD SnOx buffer then replaces the damaging sputtered stack [S28]. This is a repaired version of #i56: the 2D wide-gap cap blocked electrons. The 350 nm MgF2 variant is rejected as insulating, and sub-nm MgFx interlayers are already published [unverified, from memory]. Expected gain: [hypothesis] +0.4 to +1.0 % abs vs 33.1% from Jsc in the blue and Voc at the top interface. Confidence is low: ALD on the perovskite may cause damage, and no molecule with these band offsets has been identified. ['S14', 'S15', 'S20', 'S28', 'S4']

## Novelty check (code)
- HTL201:TTA co-assembled hole-selective SAM on the S15 textured SHJ tandem: no close match found in the searched sources (search: HTL201 TTA co-assembly asymmetric self-assembled monolayer perovskite silicon tandem | noncoplanar multidentate SAM co-assembly textured TCO SAM coverage Voc)

## Simulated-world test (ai-simworld solar.cell v1.2, code 91f3d39dc5a761e2)
- World baseline: 33.08 % vs reported 33.1 % (calibration error 0.02; gain floor 0.50 points)
- Fix rounds: 2; audit: PROBLEM

| candidate | world efficiency (%) | gain (points) | verdict |
|---|---|---|---|
| HTL201:TTA co-assembled hole-selective SAM on the S15 textured SHJ tandem | 33.38 | 0.30 | NO_EVIDENCE |
| Oxalatoborate (Na[B(C2O4)F2]) bulk additive in the TTA-buried 1.67 eV top cell | 33.42 | 0.34 | NO_EVIDENCE |
| Mobile-ion density reduction plus photoshunt-aware co-optimisation of bandgap, t | 33.08 | 0.00 | NO_EVIDENCE |
| Br-rich halide-inverted surface skin (CsF-type) at the perovskite/C60 interface  | 33.61 | 0.53 | BETTER_IN_WORLD |
| Electron-permeable dipolar n-interlayer replacing most of the C60, under a plasm | 33.04 | -0.04 | NO_EVIDENCE |

World leaves out: drift-diffusion and transport barriers (lumped series resistance only); photon recycling and luminescent coupling between subcells; Urbach tails / non-step absorptance (unless an absorptance curve is given); Auger/SRH-specific lifetime physics (dark current: radiative + diffusion-type T^3 exp(-Eg/kT) for Si, without the temperature dependence of lifetimes and diffusion lengths); degradation, ion migration, hysteresis; angle of incidence, spectral mismatch of real days (AM1.5G only)

## Result (decided by code)
**AUDIT_FAILED**: The independent audit found problems in the model, so it was not run.
- Why: after one fix round: Candidate 5 is named an electron-permeable dipolar n-interlayer under plasma-free SnOx, but the config models Huang PMMA/1 nm C60 under ALD: ere 0.001 encodes Huang residual ALD Voc loss, which the named mechanism does not cause; Candidate 5 cuts broadband parasitic_absorption from 0.04 to 0.029 and leaves absorbed_fraction at 0.93; C60 loss is blue, Huang rematched by thinning perovskite, and the scalar cut also frees NIR light the mechanism does not free; Candidate 5 r_s 3.1 has a sourced direction (Huang: thinner C60 raises Rs) but no sourced magnitude; Candidate 3 JSON is identical to the baseline; the mechanism is not expressible and must remain NOT_TESTED rather than a scored 0 pp result; Candidate 4 ere 0.0066 and sensitivity 0.0194 transfer a 1.79 eV single-junction CsF gain to a 1.67 eV TTA tandem; 0.0194 exceeds Li champion absolute ERE on a 1.50-1.51 V radiative-Voc hand estimate; Candidate 2 ere 0.0044 is a chosen x2 with no within-study control Voc; Chen 1.974 V / 20.14 mA/cm2 / FF 86.22% is confirmed only in a CSPV abstract, not the EES PDF

## What a real test would need
Laboratory fabrication or high-fidelity simulation (e.g. device-level drift-diffusion or DFT) of the top candidate, under the same conditions as the best reported result.
