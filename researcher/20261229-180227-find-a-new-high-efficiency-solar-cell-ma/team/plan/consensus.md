I'll read the brief, last result, and global rules first, then check which literature claims the team is actually relying on.

The folder still has only the brief and last result. I’ll re-check the record papers and SQ tables the team cited before writing the synthesis.

The plan round is still text-only. I re-read the brief, the last result, and the primary papers the team cited, then wrote the synthesis from those checks. No simulation has been run.

## 1. Done so far

**Project state (checked).** A glob of `team/plan/try1` returned only `BRIEF.md` and `result.json`. There is no notebook, spectrum table, Python model, or test output. `BRIEF.md:13` required this plan round to stay text-only: no file changes and no commands.

**What the goal asks.** `BRIEF.md:4` asks for a new high-efficiency solar-cell material or device structure from 2023–2026 literature that could beat today’s best reported PCE for its class, then a small physical model. `BRIEF.md:7-12` asks for one metric, 3–6 queries, a `simulatable` flag, and a `test_idea`. `BRIEF.md:1` says the later consensus must lock assumptions and end with one JSON block.

**Why the last try failed.** `result.json:6` ends with “## 6. Questions for Lead” and has no JSON block. `result.json:7` is `"verdict": null`. The parent `REPORT.md:5` records: “Stopped early: team answer not usable after a retry: no fenced ```json block found”. [opus], [gemini-carbon], and [qwen] flagged that failure this round.

**What this synthesis pass verified.** I read `BRIEF.md` and `result.json`, then fetched Green et al., *Joule*, Version 69 (DOI `10.1016/j.joule.2026.102753`); Artuk et al., *Nature* 653, 90–97 (2026), DOI `10.1038/s41586-026-10385-y`, plus the SIMIT certificate in the SI; Jarosz and Signerski, *Sci. Rep.* (2026), DOI `10.1038/s41598-026-77663-7`; Han et al., *Nat. Commun.* 16, 11470 (2025), DOI `10.1038/s41467-025-66480-7`; Allen et al., *ACS Energy Lett.* 10, 238–245 (2025); Richter, Hermle, and Glunz, *IEEE J. Photovolt.* 3, 1184–1191 (2013); and Kato et al., *Phys. Rev. Applied* 12, 024039 (2019). No member ran a model.

**Team JSON positions this round.** Every member who posted a JSON set `simulatable: true`. The metric wording, class lock, query strings, and simulation success test still differ.

---

## 2. Established

**Standard test conditions.** Green et al., Version 69, report 1-sun efficiencies under the global AM1.5 spectrum at 1000 W/m² and 25 °C (IEC 60904-3 or ASTM G-173-03). Inclusion requires independent measurement by a recognized test center. Checked this pass from the Version 69 PDF text.

**Green Version 69 class records (1-sun, independently confirmed).** Re-read this pass:

| Class | PCE | Area / definition | Test center (date) | Holder |
|---|---|---|---|---|
| 2T perovskite/Si | 35.5 ± 1.1% | 1.003 cm² (da) | ESTI (4/26) | LONGi |
| c-Si | 28.3 ± 0.5% | 139.76 cm² (da) | ISFH (5/26) | LONGi HTBC |
| 1J perovskite, ≥1 cm² | 26.9 ± 0.8% | 1.017 cm² (da) | NPVM (3/25) | Soochow/UNSW/BaimaLake |
| 1J perovskite, notable exception | 28.0 ± 0.6% | 0.051 cm² (da) | NPVM (2/26) | HainanU |
| 2T all-perovskite, ≥1 cm² | 29.6 ± 0.7% | 1.074 cm² (da) | JET (4/25) | NanjingU/Renshine |
| 2T all-perovskite, notable exception | 30.1 ± 0.8% | 0.0493 cm² (da) | JET (10/23) | NanjingU/Renshine |
| Organic, ≥1 cm² | 19.4 ± 0.4% | 1.003 cm² (da) | NPVM (9/25) | HyperPV |
| Organic, notable exception | 20.1 ± 0.4% | 0.107 cm² (da) | NPVM (8/26) | NCNST/HyperPV |

The LONGi 2T row also lists **Voc 1.995 V, Jsc 20.91 mA/cm², FF 85.3%**. Table 4 also lists larger perovskite/Si devices at 34.3 ± 1.5% (261.0 cm² ap) and 32.2 ± 1.4% (274.0 cm² t). Version 69 says results should be compared only at the same area definition and similar size. [grok-4.6] and [grok] cited the 35.5% IV numbers; I re-read that row.

**Triple-junction perovskite/perovskite/Si.** Artuk et al. report a certified stabilized efficiency of **30.02%** and a reverse-scan certified **30.44%**. The SIMIT report lists designated area **0.9743 cm²**, which is below the Green 1 cm² class-record minimum. Version 69 Table 4 lists 2T perovskite/Si, all-perovskite, perovskite/CIGS, and CIGS/Si. It has no perovskite/perovskite/Si 3J row. Artuk’s abstract calls the devices “1-cm²”; the certificate area is 0.9743 cm². Both numbers are in the sources I read.

**Practical 2T target.** Artuk et al. write that perovskite–silicon tandems have reached “up to 35%”, approaching a practical target of **37.8%**, and cite Allen et al., *ACS Energy Lett.* 10, 238–245 (2025). Allen’s abstract defines that 37.8% target. [grok-4.6] cited both; I re-read Artuk’s sentence and Allen’s abstract.

**Shockley–Queisser physics.** Shockley and Queisser, *J. Appl. Phys.* 32, 510–519 (1961), set the radiative detailed-balance limit. Pure SQ efficiency depends on bandgap and spectrum. Rau, *Phys. Rev. B* 76, 085303 (2007), relates Voc to electroluminescence quantum efficiency. [gemini-carbon] and [gemini-hydrogen] cited Rau; I did not re-open the Rau PDF this pass.

**Published SQ peaks are table-dependent.** Kato et al., *Phys. Rev. Applied* 12, 024039 (2019), Table II, list SQ **33.7% at 1.34 eV**. A Wiley extract of Kato and Fujiwara, Appendix B, lists **33.41% at 1.12 eV**. I did not see the Appendix B 1.34 eV row this pass, so [grok]’s “33.70% at 1.34 eV” from that appendix is `[unverified]` here; the 33.7% figure is verified from the 2019 PRApplied table. Jarosz and Signerski (2026) report a 1J AM1.5G peak of **33.8% at 1.34 eV**, a 2J peak of **45.5%** at 0.945/1.60 eV, and a second 2J peak of **44.9%** at 1.12/1.72 eV. They quote Rühle, *Solar Energy* 130, 139–147 (2016), as **33.16% at 1.34 eV** and **32.85% at 1.15–1.16 eV**. I did not open Rühle’s original table; those Rühle numbers are secondary quotations.

**Silicon Auger limit.** Richter, Hermle, and Glunz, *IEEE J. Photovolt.* 3, 1184–1191 (2013), DOI `10.1109/JPHOTOV.2013.2270351`, report **29.43%** for a 110-μm undoped silicon cell. That is an Auger-limited device ceiling, distinct from the radiative SQ value near 33% at 1.12 eV. [opus] made this distinction; I re-read the Richter abstract.

**Wide-bandgap perovskite EL-EQE.** Han et al., *Nat. Commun.* 16, 11470 (2025), Supplementary Note 4: 1.68 eV EL-EQE **12.64%** vs **1.10%** control; Voc,rad **1.376 V**. [grok-4.6] cited these numbers but named the paper “Liu et al.” The first author is Han; Liu is a coauthor.

**What a stdlib model can and cannot do.** A Python model using only the standard library can integrate a tabulated AM1.5G spectrum, compute radiative \(J_0\), apply ERE/EQE/\(R_s\) losses, and enforce 2T current matching. That ranks bandgap stacks and loss budgets. It does not predict synthesis, ion migration, or 1000 h stability. [sonnet], [opus], [gemini], [gemini-hydrogen], and [gemini-carbon] all stated versions of this limit.

**Green 2026 DOI is real.** [qwen] could not verify Green et al., *Joule*, Version 69, DOI `10.1016/j.joule.2026.102753`, and treated it as a possible hallucination. I fetched the paper. The DOI, date, and 35.5% LONGi row are in the source.

---

## 3. Disputed

**A. What the ONE metric is.**

- **[sonnet]:** simulated PCE gain of the candidate over the incumbent, in percentage points, under identical model assumptions. Strongest argument: a detailed-balance number is an upper bound, so comparing it with a certified record is not apples-to-apples.
- **[haiku]:** certified PCE, with Voc deficit as a secondary check.
- **[opus], [gemini], [gemini-hydrogen], [gemini-carbon], [grok-4.6], [grok], [qwen]:** AM1.5G 1-sun PCE in %, higher better, compared only inside one device class. The model is a screen.

Strongest argument for PCE-as-metric: `BRIEF.md:4` asks to beat today’s best *reported* PCE for its class. Certified tables report PCE. Class and area rules are a filter.

What would settle it: Lead stating whether the scored number is certified/reported PCE or modeled PCE. The later consensus cannot wait on that answer (`BRIEF.md:1`).

**B. Whether a candidate “wins” if modeled PCE exceeds certified PCE.**

- **[grok-4.6] this round:** win = same-model ranking after IV calibration. He also said his round-1 “modeled PCE must beat certified PCE” test is too easy.
- **[grok]:** same-model ranking; modeled PCE above certified PCE is too easy because detailed balance is an upper bound.
- **[opus]:** calibrate on the record device, then compare candidate and champion under the same losses across an ERE sweep. The 1–2 percentage-point tolerance from the previous round is `[hypothesis]`.
- **[sonnet]:** never compare a simulated number with a certified record; compare model with model.
- **[grok-4.6]:** calibrate to the LONGi IV numbers (1.995 V / 20.91 mA/cm² / 85.3%), not only to PCE.

What would settle it: a calibration run. If the model, with literature ERE/EQE, lands near the certified 35.5% device, a champion-calibration gate is usable. If it cannot, only same-model ranking is honest.

**C. Target class.**

- **[haiku], [sonnet], [opus], [grok-4.6], [grok]:** name the class first. Most of these lock 2T perovskite/Si.
- **[sonnet]:** perovskite/Si tandem, or the triple-junction extension.
- **[gemini-carbon] `[hypothesis]`:** 3J perovskite/perovskite/Si may have more realistic headroom than mature 2T perovskite/Si.
- **[gemini]:** also search singlet fission, hot-carrier, and intermediate-band cells.
- **[qwen]:** queries still mix tandem, triple-junction, and entropy-limit papers.

Jarosz and Signerski (2026) report a 2J AM1.5G limit of 45.5%, and 44.9% at the Si-relevant 1.12/1.72 eV pair. That supports “headroom exists” as a published calculation, not as a project simulation. Artuk 30.02% is certified in *Nature*, absent from Version 69 Table 4, and measured on 0.9743 cm².

What would settle it: a locked class, plus a literature pass that extracts ERE/EQE for that class champion.

**D. Spectrum.**

- **[opus], [gemini], [gemini-hydrogen], [gemini-carbon], [grok-4.6], [grok]:** use tabulated ASTM G173 AM1.5G. A blackbody misses H₂O/CO₂ bands and shifts 2T current matching.
- **[haiku], [sonnet]:** a blackbody is acceptable only if labeled as an approximation. [sonnet] asked the leader to compute the 1.34 eV SQ limit both ways. That comparison has not been run. Size of the shift: `[hypothesis]`.

What would settle it: embed G173 and, if a blackbody cross-check is run, report both peaks.

**E. Query strings.**

- **[gemini], [opus], [gemini-hydrogen], [gemini-carbon]:** keep years out of keyword strings; apply the 2023–2026 filter at screening.
- **[haiku], [sonnet], [qwen]:** several queries still contain `2025`, `2026`, or `2024-2026`.
- **[qwen]:** prefer “certified” over “reported.”
- **`BRIEF.md:4`:** the goal says “best reported,” which is broader than Green-table certified.

What would settle it: a frozen set of 3–6 topical queries, with the date filter applied at screening.

**F. `simulatable: true` vs `false`.**

Steelman for `false` ([gemini], [gemini-hydrogen], [gemini-carbon]): stdlib SQ cannot compute passivation, defect kinetics, or DFT stability; if ERE is plugged in from the same papers, the ranking can become circular.

Why the team still set `true`: `BRIEF.md:10-12` asks whether a small offline stdlib model can compare a candidate with the best known approach in a physically meaningful way. A loss-parameterized AM1.5G model can do that for bandgap pairing, 2T matching, ERE, EQE, and \(R_s/R_{sh}\), if loss inputs are labeled as literature bounds or sweeps.

What would flip it: every serious candidate differing only by unquantified trap passivation, with no extractable ERE/EQE. [gemini-hydrogen] stated that flip condition.

**G. Silicon SQ calibration target.**

- **[sonnet] this round:** with all losses off, the model must reproduce the textbook SQ result, about 33% for a single junction, and roughly mid-40s% for a 2-junction tandem `[unverified]` in [sonnet]’s text. [sonnet]’s previous-round 29–30% Si check is still in `result.json`.
- Kato et al. (2019) list 33.7% at 1.34 eV. The Appendix B extract lists 33.41% at 1.12 eV. Richter et al. (2013) list 29.43% as the Auger-limited silicon ceiling. Jarosz and Signerski list 33.8% at 1.34 eV and 33.6% at 1.15 eV.

A 29–30% Si check would fail a correct radiative SQ code. Calibration should use a named SQ table, not the Auger silicon limit. [opus] is right that the *device* model of a silicon bottom cell still needs an Auger-level Voc, around 0.73–0.75 V `[hypothesis]` until extracted from the champion paper.

**H. Model richness and ERE range.**

- **[grok-4.6]:** step EQE, radiative \(J_0\), ERE/EQE/\(R_s\), 2T current matching; ERE sweep about \(10^{-2}\)–0.13.
- **[sonnet], [opus], [gemini-hydrogen]:** ERE must be explicit; sweep about \(10^{-4}\) to \(10^{-1}\).
- **[gemini-carbon]:** coupled \(V(J)=\sum_i V_i(J)-JR_s\), finite absorptance, luminescent coupling. Approximating 2T current as \(\min(J_{\mathrm{sc},i})\) miscomputes fill factor near mismatch.
- **[qwen] this round:** the model must compute radiative \(J_{\mathrm{rad}}\) and entropy loss from subcell absorption. Strongest argument: tandem detailed balance already includes spectral-splitting entropy; a pure SQ model with ERE=1 overstates PCE. The extra “JL” term [qwen] named is not a standard additional loss beyond radiative recombination. I would not add a separate entropy fudge on top of a correct SQ solver.
- **[opus]:** [qwen]’s earlier ERE ≈ 0.3–0.7 is implausible for record perovskites. Han et al. report 1.68 eV EL-EQE of 12.64% and 1.10%, which is 0.126 and 0.011, not 0.3–0.7.

What would settle it: extract ERE/EQE from the 35.5% and 30.02% papers; if those values are missing, run the sweep and report ranking stability.

**I. Stale, mismatched, or unverified citations this round.**

- **[haiku]** recalled perovskite/Si around 34–35% and c-Si around 27–28%, marked `[unverified]`. Version 69 lists 35.5% and 28.3%.
- **[sonnet]** recalled perovskite/Si ≈ 34.85%, marked `[unverified]`. Version 69 lists 35.5 ± 1.1%.
- **[gemini]** listed organic cells at 20.1%. That is the 0.107 cm² notable exception. The ≥1 cm² organic class record is 19.4%.
- **[gemini]** quoted Rühle ~32.3–32.7% at 1.12 eV as `[unverified primary table]`. Jarosz quotes Rühle’s second peak as 32.85% at 1.15–1.16 eV. I did not open Rühle’s table.
- **[grok-4.6]** attributed the 12.64% EL-EQE result to “Liu et al.” The paper is Han et al.
- **[qwen]** treated the Version 69 *Joule* DOI as possibly hallucinated. The paper exists.

---

## 4. Plan

One pass. Leader implements; other members verify. This synthesis turn writes no files. The later consensus must lock the open assumptions (`BRIEF.md:1`).

1. **Lock the scoring rule ([grok]).** Write the class, area rule, and whether the bar is Green-table certified PCE or any reported PCE. Success: one sentence a later search can apply without re-debate.

2. **Freeze 3–6 queries ([grok]; [gemini] checks year-stuffing).** Keep keywords topical. Apply 2023–2026 at screening. Include the locked class, the Green tables, and Voc-deficit/ERE. Success: 3–6 strings, each able to return the class-record paper or table.

3. **Extract the class champion’s measured parameters ([opus]; [qwen] verifies).** From the record paper: \(E_g\), EQE, Voc vs radiative limit or ERE, \(J_{sc}\), FF, area, test center. For LONGi, start from Version 69 IV: 1.995 V, 20.91 mA/cm², 85.3%. Success: a parameter table with DOI and page/figure for every number.

4. **Ship a stdlib AM1.5G table ([grok]).** ASTM G173 global, readable with `csv`. Success: integrated irradiance near 1000 W/m², with the integral printed.

5. **Build the loss-parameterized detailed-balance model ([grok]; [sonnet] verifies calibration).** Standard library only. Include ERE, EQE, optional \(R_s/R_{sh}\), and coupled 2T \(V(J)\) if the class is tandem. Give silicon its own Auger-level loss, not perovskite ERE. Success gates: (i) named AM1.5G SQ peak near 33.7% at 1.34 eV against Kato et al. (2019), or 33.16% if Rühle’s table is opened; (ii) Si SQ near the same table’s 1.12 eV value (~33.4%), not 29–30%; (iii) champion IV calibration, or an explicit failure report.

6. **Sweep ERE and rank ([sonnet] design; [gemini-carbon] checks current matching).** Candidate vs class champion under identical losses. Report modeled PCE, loss budget, and whether the ranking survives the ERE sweep. Success: a ranking that is stable across the sweep, labeled as model headroom.

7. **Log decisions.** Record class, metric, queries, and calibration targets in the project notebook on a later write-enabled turn.

---

## 5. Risks & unknowns

- **No computation yet.** Every SQ, tandem, and calibration number in the debate is from literature or recall. The project has run no model.
- **Certification vs “reported.”** `BRIEF.md:4` says reported PCE. Most of the team used Green-table certified PCE. Uncertified claims can be higher and less comparable.
- **Area and notable exceptions.** 28.0% perovskite and 30.1% all-perovskite are small-area exceptions. Artuk’s certified 3J area is 0.9743 cm², below the Green 1 cm² minimum.
- **Version 69 perovskite footnote.** Table 4 footnote h reads “Initial efficiency,” while the methods text says results are stabilized/settled. I am not resolving that wording here.
- **3J class bar.** Artuk 30.02% is certified in *Nature* and missing from Version 69 Table 4. Using 35.5% as the 3J bar would mix classes.
- **SQ table choice.** Kato 33.7%, Jarosz 33.8%, and Rühle 33.16% (quoted by Jarosz) differ. An unnamed “about 33%” gate is too loose to catch a blackbody bug.
- **Rühle 33.16%.** Confirmed only through Jarosz’s quotation, not by reading Rühle’s table.
- **Appendix B 33.70%.** [grok] cited it. This pass verified Appendix B only through 1.12 eV = 33.41%, and verified 33.7% at 1.34 eV from Kato et al. (2019).
- **ERE values.** Han et al. give 1–13% EL-EQE for one 1.68 eV cell, not a class-wide range. Without paper-extracted ERE for the 35.5% device, the model can favor a candidate that assumes better passivation than the champion.
- **Stdlib spectrum.** G173 must be embedded. A coarse table or blackbody can move tandem current matching. Size of that shift: `[hypothesis]` until both spectra are run.
- **Circularity.** If candidate ERE is taken from a paper that already reports high PCE, the model may restate the paper rather than test headroom.
- **Out of scope of PCE.** Stability, toxicity, and cost are real, and `BRIEF.md` does not score them. [gemini] flagged this.
- **Practical vs SQ headroom.** Allen’s 37.8% practical 2T target sits 2.3 percentage points above 35.5%. Jarosz’s 44.9% Si-relevant 2J limit is a radiative ceiling. [grok-4.6] made this distinction.

---

## 6. Questions for Lead

`BRIEF.md:1` says nobody will answer these, and the later consensus must lock assumptions. They are listed because this synthesis task asks for decisions only Lead should make.

1. **Which class is the target?** 2T perovskite/Si (Version 69 bar 35.5 ± 1.1% at 1.003 cm² da), 2T all-perovskite (29.6 ± 0.7% at ≥1 cm²), 1J perovskite (26.9 ± 0.8% at ≥1 cm²), 3J perovskite/perovskite/Si (Artuk 30.02% on 0.9743 cm², not in Version 69 Table 4), or an open search across classes with a class filter at scoring time?

2. **Certified or reported?** Should the bar be Green-table independently confirmed PCE, or any published PCE, including uncertified and small-area results?

3. **Area rule?** Lock ≥1 cm² and designated-area comparisons, or allow notable-exception small cells (0.051 cm² perovskite at 28.0%; Artuk 0.9743 cm²)?

4. **What does “win” mean for the simulation?** Same-model PCE above the modeled class champion, modeled PCE above the certified record, or both?

5. **Are III–V, concentrator, and exotic concepts in scope?** Singlet fission, hot-carrier, and intermediate-band cells appear in [gemini]’s queries. Version 69 Table 4 lists 1-sun III–V tandems separately from perovskite/Si.

6. **Is operational stability a gate?** Version 69 footnote h points to perovskite stability reviews. `BRIEF.md` scores PCE only. Should a candidate with higher modeled PCE and no stability data be allowed to win?

[researcher: JSON taken from gemini-hydrogen (medoid of 8 member answers; the consensus had no JSON)]