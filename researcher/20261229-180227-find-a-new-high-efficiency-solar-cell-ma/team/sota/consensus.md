I'll verify the brief and pack text first, then write the synthesis from what the team actually checked.

The omitted earlier turns may still hold haiku’s pick and any other dissent. I’ll check transcripts and re-read the PCE lines in the brief.

I’ll re-read the remaining abstracts so the synthesis only uses numbers I checked in `BRIEF.md`.

The pack’s highest certified PCE is **34.9%** for perovskite/Si tandems, quoted in [S12] (`BRIEF.md:31`). I re-read that line this pass. The project folder still holds only `BRIEF.md`; no model, notebook, or test output exists.

## 1. Done so far

**Project state (checked).** A glob of `team/sota/try1` returned one file: `BRIEF.md`. There is no simulation code, spectrum table, notebook, or result JSON on disk. `BRIEF.md:61` required this SOTA round to stay text-only: no file changes and no commands.

**What this round actually did.** Members extracted PCE numbers from the evidence pack. I re-read `BRIEF.md` this pass, including the SOTA abstracts at lines 9, 11, 13, 15, 17, 19, 23, 25, 27, 29, 31, 33, 35, 37, and 39, and the truncated entries at lines 40–53. No member ran a Shockley–Queisser calculation, an AM1.5G photon-flux integral, or a fill-factor loss model.

**What was posted, not saved.** [grok] posted a JSON pick of 34.9% from [S12] in the previous turn. That JSON is in the debate transcript only. It is not a project file.

**What was not computed.** [haiku] asked for an implied \(J_\mathrm{sc}\) check on [S1] and a comparison with the AM1.5G photon flux above 1.67 eV. The flux integral was not run. From [S1] (`BRIEF.md:9`), if one assumes the certified 23.42%, \(V_\mathrm{oc}\) 1.268 V, and certified FF 86.8% belong to one measurement, then \(J_\mathrm{sc} = 23.42 / (1.268 \times 0.868) \approx 21.28\,\mathrm{mA\,cm^{-2}}\). That arithmetic is mine. The three numbers are not labeled as one scan in the abstract, so the implied current is `[unverified]`.

**Prior plan round (separate folder).** `team/plan/consensus.md` and `REPORT.md` belong to the earlier plan step. This SOTA folder did not reuse those extra-pack fetches.

## 2. Established

**Highest certified PCE in the pack.** [S12] states: “reaching a certified power conversion efficiency of 34.9% by 2025” (`BRIEF.md:31`). The class named in that sentence is perovskite/Si tandem. Checked this pass by [grok]; also quoted by [sonnet], [opus], [gemini], [grok-4.6], [gemini-hydrogen], [gemini-carbon], and [qwen].

**Nearby review figures.** [S15] reports announced double-junction cells (PSDJSCs) at 34.85% (`BRIEF.md:37`). [S3] says certified PSTSC PCEs are “approaching approximately 35%” (`BRIEF.md:13`). Checked this pass by [grok]. [S3] is an approximate bound, not a device PCE.

**Highest primary, area-stated monolithic result in the pack.** [S8] reports 32.19% at 1 cm² active area, certified 31.54%, for a perovskite/SHJ tandem using 2PhPA-CzH (`BRIEF.md:23`). Checked this pass by [grok]; cited by every member who posted a class table.

**Other pack PCEs, checked this pass against the abstracts:**

| Class | Value | Source |
|---|---|---|
| Monolithic perovskite/SHJ, 1.04 cm² | 31.5% | [S11] `BRIEF.md:29` |
| Monolithic perovskite/TOPCon tandem | 31.32%, \(V_\mathrm{oc}\) 1.931 V, FF 81.54% | [S9] `BRIEF.md:25` |
| 2T perovskite/Si, 1 cm² | certified \(V_\mathrm{oc}\) 2 V; PCE “in excess of 31%” | [S13] `BRIEF.md:33` |
| 2T perovskite/Si, 60 cm² | certified 28.9% | [S13] `BRIEF.md:33` |
| 4T mechanically stacked perovskite/Si | 30.97% | [S1] `BRIEF.md:9` |
| Flexible monolithic perovskite/c-Si, 1.04 cm² aperture | certified 29.88%; steady-state 29.2% | [S10] `BRIEF.md:27` |
| Perovskite/perovskite/Si 3J, 1 cm² | third-party reverse-scan 27.06%; \(V_\mathrm{oc}\) 3.16 V | [S14] `BRIEF.md:35` |
| Same 3J class, 16 cm² | certified steady-state 23.3% | [S14] `BRIEF.md:35` |
| All-inorganic 4T tandem | certified 21.54%; top cell certified 17.10% | [S4] `BRIEF.md:15` |
| 1.67 eV inverted WBG single junction | >24% lab; certified 23.42%; \(V_\mathrm{oc}\) 1.268 V; certified FF 86.8% | [S1] `BRIEF.md:9` |
| 1.68 eV WBG single junction | 22.83% | [S8] `BRIEF.md:23` |
| 1.68 eV WBG single junction | 22.3% | [S11] `BRIEF.md:29` |
| Single-junction pack figures | perovskite 27.0%; Si 27.6%; organic 19.2% | [S16] `BRIEF.md:39` |
| c-Si theoretical PCE limit | 29.4% | [S15] `BRIEF.md:37` |
| Perovskite-based 3J lab cells | “over 30%” | [S16] `BRIEF.md:39` |

**Missing metadata in the pack.** No abstract prints “AM1.5G”, “1-sun”, or “STC”. The only occurrence of that wording is the metric definition at `BRIEF.md:5`. [S17]–[S23] are truncated (`BRIEF.md:40-53`) and contain no usable PCE. Checked this pass by [grok]; [gemini-carbon] and [gemini] made the same observation.

**Loss mechanisms named in the pack.** [S6] attributes the remaining tandem gap mainly to fill factor, including series resistance, illumination photoshunt from moderate CTL mobility, and Si two-diode behaviour (`BRIEF.md:19`). [S5] identifies buried-interface loss as the dominant bottleneck in WBG inverted PSCs (`BRIEF.md:17`). [S2] states that SHJ bottom cells have \(V_\mathrm{oc}\) >740 mV, that TOPCon-based tandem certified efficiencies still lag SHJ, and that preliminary simulations predict comparable PCE (`BRIEF.md:11`). Checked this pass by [grok].

## 3. Disputed

**A. What number is `best`.**

- **[haiku]:** `best` = 31.54% certified from [S8], because that is the strongest primary result with area, and 34.9% is a review claim whose primary certificate was not checked.
- **[sonnet], [opus], [gemini], [grok-4.6], [gemini-hydrogen], [gemini-carbon], [qwen], [grok]:** `best` = 34.9% certified from [S12], with [S8] kept as the area-matched primary baseline.

Steelman for [haiku]: `BRIEF.md:5` asks for matched architecture and area class. [S12] gives neither area nor 2T/4T stack. A later “beat SOTA” claim against 34.9% would compare a modeled or lab cell with an unnamed review record.

Strongest argument for 34.9%: `BRIEF.md:57` asks for the best reported value of the metric in the pack. [S12] is an explicit certified PCE, higher than every primary number in the pack. Using 31.54% would understate the pack bar.

What would settle it: the primary certificate behind [S12], with area, architecture, and test lab. That document is not in the pack.

**B. Whether [S15] corroborates [S12].**

- **[opus], [sonnet], [gemini], [grok-4.6], [gemini-carbon]:** 34.85% likely rounds to 34.9%. [gemini] and [gemini-carbon] labeled the identity a `[hypothesis]`.
- **[haiku]:** “PSDJSCs” is ambiguous and might be all-perovskite.
- **[grok]:** the acronym is not expanded in the abstract; perovskite/Si is inferred from “perovskite-on-silicon-based” context (`BRIEF.md:37`) and remains `[unverified]`.

What would settle it: [S15]’s expanded acronym or the cited announcement.

**C. Quote and source list.**

- **[opus], [sonnet]:** put both `S12` and `S15` in `best.sources`.
- **[gemini], [gemini-carbon], [grok-4.6], [grok]:** `best.sources` = `["S12"]` only, because the quote must appear in that source’s abstract (`BRIEF.md:58`).
- Quote punctuation: [gemini] and [gemini-hydrogen] included the trailing period; [opus], [grok-4.6], and [grok] omitted it. Both strings occur in `BRIEF.md:31`.

What would settle it: the schema rule at `BRIEF.md:58`. The quote must be word-for-word from one abstract.

**D. Whether [S12] is an SHJ device.**

- **[qwen]:** label the 34.9% record as perovskite/Si with an SHJ bottom cell, initialize a later model at SHJ \(V_\mathrm{oc} \approx 740\) mV, and treat TOPCon as trailing toward ~34.5%.
- **[grok] and the rest of the room:** [S12] does not name the bottom-cell type.

[qwen]’s 740 mV figure is in [S2] (`BRIEF.md:11`). The ~34.5% TOPCon target is not in the pack. [S2] also says the SHJ–TOPCon \(V_\mathrm{oc}\) gap has “significantly narrowed,” which is weaker than [qwen]’s “voltage gap exists” gloss. [qwen] also listed laser doping and atomic hydrogenation as SHJ cost drivers; [S2] lists laser-assisted firing and atomic hydrogenation among TOPCon process adaptations (`BRIEF.md:11`).

What would settle it: the primary paper for the 34.9% cell, naming SHJ or TOPCon.

**E. Area assigned to [S9].**

- **[opus], [gemini], [gemini-carbon]:** treated 31.32% as a 1.0208 cm² tandem.
- **[grok]:** 0.0414 cm² and 1.0208 cm² are the WBG single-junction areas for the \(V_\mathrm{oc}\times\mathrm{FF}\) products; the tandem is called “large-area” without a stated tandem area (`BRIEF.md:25`).

What would settle it: the [S9] full text, which this round was not allowed to fetch.

**F. [S14] certification language.**

- **[sonnet]:** called 27.06% “certified.”
- **[S14] abstract:** “third party-verified reverse-scan”; the certified figure is 23.3% steady-state at 16 cm² (`BRIEF.md:35`).

What would settle it: already settled by the abstract wording.

**G. Later simulation bar.**

- **[opus]:** after realistic losses, a 1.67–1.68 eV / Si 2T model should land between 31.5% and 34.9%, or the model needs explaining. Use [S6] and [S13] for loss inputs.
- **[gemini]:** include photoshunt and Si two-diode behaviour, not only series resistance.
- **[qwen]:** run SHJ and TOPCon cases separately.

What would settle it: a calibrated model in a later step. No model exists yet.

## 4. Plan

One pass. Leader implements; other members verify. This synthesis turn writes no files.

1. **Lock the SOTA JSON ([grok]).** `best.value` = 34.9, `best.unit` = `%`, `best.sources` = `["S12"]`, quote copied from `BRIEF.md:31`. State in `approach` that area, 2T/4T, certifier, and AM1.5G wording are absent, and that [S8] 31.54% at 1 cm² is the primary area-matched baseline. Success: one JSON block matching `BRIEF.md:64-123`, with every number tagged by source id.

2. **Keep class tables separate ([gemini-carbon] drafts; [haiku] checks certification words).** Separate 2T ~1 cm², TOPCon, 4T, flexible, 60 cm², 3J, all-inorganic, and single-junction. Success: no claim that mixes [S14] reverse-scan 27.06% with “certified,” and no claim that [S9] tandem area is 1.0208 cm² unless the abstract says so.

3. **Do not treat [qwen]’s SHJ label as fact ([grok]).** Record [S2]’s SHJ \(V_\mathrm{oc}\) >740 mV as a bottom-cell property, not as a property of the [S12] record. Success: `approach` does not say “SHJ Bottom Cell” for 34.9%.

4. **Hold the implied-\(J_\mathrm{sc}\) check ([haiku] requested; [grok] runs only if a later step allows commands).** If the three [S1] numbers are later shown to be one scan, compare ~21.3 mA cm⁻² with the AM1.5G integral above 1.67 eV. Success: a printed integral, or an explicit “not computed” label.

5. **Defer the physical model to the next research step.** Inputs already named in-pack: 1.67–1.68 eV top cells ([S1], [S8], [S11]), FF/photoshunt ([S6]), QFLS gain ~100 mV ([S13]). Success for this SOTA pass: the 34.9% / 31.54% pair is written down as two different bars.

## 5. Risks & unknowns

- **Secondary records.** 34.9% and 34.85% are review claims. Device, lab, area, and architecture are unknown from the pack. Confidence that 34.9% is the highest *pack* number: high. Confidence that it is the 2026 world record: unknown from this pack.
- **STC assumption.** Certified PV reports usually imply AM1.5G 1-sun STC. No abstract in this pack says so (`BRIEF.md:5` is the metric, not a source).
- **Rounding hypothesis.** 34.85% and 34.9% may be the same announcement. The abstracts do not identify the device.
- **[S12] may be stale relative to 2026 papers.** [S3] (2026) still says “approaching approximately 35%” (`BRIEF.md:13`). Extra-pack tables were used in the plan round; they are outside this SOTA task.
- **Line-number slips.** [grok-4.6] cited the [S12] quote at `BRIEF.md:32` and [S8] at `BRIEF.md:27`. The abstracts are at lines 31 and 23. The numbers themselves match.
- **[S16] “over 30%”.** No device, area, or certification. [S14]’s measured 3J numbers are lower.
- **[S1] mixed metrics.** “Over 24%,” \(V_\mathrm{oc}\) 1.268 V, certified FF 86.8%, and certified 23.42% may not be one scan.
- **No computation yet.** Any later claim that a candidate beats 34.9% needs a model whose losses are stated. A lossless detailed-balance number is an upper bound, not a device PCE.
- **What would change the 34.9% pick:** pack text showing 34.9% is theoretical, uncertified, or a different class; or a later instruction that only primary certificates count.

## 6. Questions for Lead

1. Should `best` be the highest certified number in the pack (34.9%, [S12]), even without area, or the highest primary certified result with area (31.54% at 1 cm², [S8])?
2. May later steps use literature outside this pack, such as a Green efficiency table, or must the bar stay pack-only?
3. For the later “beat SOTA” test, is the class 2T perovskite/Si at ~1 cm², or any perovskite/Si tandem including 4T and 60 cm²?
4. Should a modeled PCE be allowed to “beat” a certified record, or only to rank candidates against a champion under the same losses?

[researcher: JSON taken from opus (medoid of 4 member answers; the consensus had no JSON)]