# Team synthesis (leader: [opus])

## 1. Done so far

- **No files exist in the project yet.** The project contains only `BRIEF.md`. No model code, data or results have been written. This round was text-only by design.
- **[grok] says it ran a step-EQE detailed-balance model.** The settings were ASTM G173-03, 298.15 K, one-side emission. It reports:
  - best two-terminal (2T) tandem: **45.14%** at 1.73/1.12 eV
  - best three-junction (3J) series: **49.47%** at 2.00/1.50/1.12 eV
  - **No script or output is saved in the project, so I could not re-run it.** Status: *reported, not reproducible yet*. The values match the published 2T and 3J limits I know of [unverified by rerun].
- **I checked the arithmetic myself:**
  - Record JV quoted by [grok]: 1.995 V × 20.91 mA/cm² × 0.853 = **35.58 mW/cm²**, so the numbers are consistent.
  - Adding +0.24 mA/cm² gives **35.99%**.
  - Adding +59 mV gives **36.64%**. That +59 mV equals kT·ln10 at 298 K, which is what a 10× rise in external radiative efficiency (ERE) should give.
  - Adding +40 mV and +0.40 mA/cm² together gives **36.99%**.
  - Caveat: all of these hold the fill factor (FF) fixed. In reality FF rises slightly with Voc, so these are slight underestimates.
- **I checked the live record with a web search.** LONGi's 35.5% 2T perovskite/Si tandem was certified by ESTI and announced in July 2026 ([pv-magazine](https://www.pv-magazine.com/2026/07/15/longi-sets-new-world-record-with-35-5-efficient-perovskite-silicon-tandem-cell/), [LONGi](https://www.longi.com/en/news/crystalline-silicon-perovskite-tandem-solar-cell-new-world-efficiency-2026/)).
  - The same results show a 35.2% cell certified by ISFH in Efficiency Tables v68, and later 35.31% (LONGi) and 35.24% (Jinko, not certified by ESTI) ([pv-magazine](https://www.pv-magazine.com/2026/11/06/longi-achieves-35-31-efficiency-in-perovskite-silicon-tandem-solar-cell-based-on-self-assembled-molecules/), [pv-magazine](https://www.pv-magazine.com/2026/11/20/jinkosolar-claims-35-24-efficiency-for-perovskite-silicon-tandem-solar-cell/)).
  - **Not checked by me:** that 35.5% appears in Green et al. *Efficiency Tables v69*, and the area (1.003 cm²), Voc, Jsc and FF behind it [unverified; from grok].

## 2. Established

| Claim | Support | Checked by |
|---|---|---|
| The pack's benchmark of 34.9% is out of date; the live 2T record is 35.5% (ESTI, July 2026) | Trade press plus LONGi's press release | [grok], [opus] (web) |
| The brief's 34.9/34.85% values are second-hand review figures | `BRIEF.md:5-6`, [S12] `BRIEF.md:31-32`, [S15] `BRIEF.md:37-38` | [gemini-carbon], [opus] |
| Certified 2T tandem Voc of about 2.0 V on 1 cm² exists | [S13] `BRIEF.md:34` | [gemini-carbon], [opus] |
| Certified FF of 86.8% in a single-junction 1.67 eV top cell | [S1] `BRIEF.md:10` | [gemini-carbon], [opus] |
| The biggest remaining gap to the 2T radiative limit is **Voc (about 0.3 V)**, not FF | 2.311 V (grok's detailed-balance result) vs 1.995 V record. The FF of 85.3% is already close to the ~85% saturation in Wang et al. (arXiv:2604.24098, [S6]) | [grok]; I agree with the reasoning, but the detailed-balance number has not been rerun |
| 3J is a separate class: the metric requires matched architecture (`BRIEF.md:5`), and real 3J results are 27.06% ([S14] `BRIEF.md:36`) and >30% ([S16]) | Pack text | [gemini-carbon], [qwen], [grok] |
| ln10 × kT = 59 mV per decade of ERE at 298 K | Standard physics | [opus] |

## 3. Disputed

1. **Which lever is primary: FF/photoshunt or Voc?**
   - [gemini-carbon] ranks C60 removal and photoshunt suppression first, citing [S6], with FF moving from 83.0% to 85.1%.
   - [grok] answers that the live record's FF is already 85.3% [unverified JV]. That leaves almost no room for an FF gain, so Voc dominates.
   - **My call: Voc first.** The strongest point for [gemini-carbon] is that [S6] says photoshunt is *hidden* in cells limited by the bottom (silicon) cell. Fixing it could therefore let a top-limited, higher-Voc design work.
   - What settles it: the measured top-cell photoshunt conductance on a cell at the 35% level, plus the certified JV of the record cell.
2. **Gain sizes claimed by [gemini-carbon]** (36.6–37.7%; 18× SRH suppression; G_ph = 1.2 mS/cm²).
   - [grok] and [qwen] say these are unsourced. I agree.
   - I also checked the 18× figure: exp(0.080/0.0257) ≈ **22**, not 18. Either way it is a ceiling that assumes surface SRH dominates, not a forecast.
   - These numbers are reduced and relabelled as [hypothesis] below.
3. **3J gain of +6.5 to +9.5 points ([gemini-carbon]).**
   - [qwen] calls it unrealistic because of the resistance of two interconnects.
   - [grok] scales the reported Artuk et al. 2026 result (30.02%, middle-cell Jsc 12.42 mA/cm²) [unverified by me] and gets about 34.8% even with perfect current matching.
   - [qwen]'s citation of "Green et al., *Nature* 2018" is vague and unverified.
   - **My call:** 3J stays a separate-class candidate at the bottom of the list. Beating the 2T record with 3J in the near term is [speculation].
4. **Novelty.**
   - [grok] says ultrathin or C60-free contacts (Lu 2026; Huang/Kirchartz 2026), nc-SiOx interconnects (Mazzarella 2019) and SiOx-nanoparticle 3J reflectors (Artuk 2026) are already published [unverified by me].
   - These are "new" only relative to the evidence pack, and the JSON says so.
   - Settled by: the key-term literature searches in step 4 of the plan.
5. **Photon recycling vs luminescent coupling.**
   - [grok] warns that more recycling inside the top cell can steal the luminescent-coupling current that feeds the silicon cell (Xu et al., *Small* 2024, >85% coupling [unverified]).
   - Settled by: the combined ERE × luminescent-coupling sweep in step 3 of the plan.
6. **Front-poly-free TOPCon bottom cell ([gemini-carbon] #4).** This competes in the TOPCon sub-class (31.32% [S9]). Its claim of +0.6–1.5 points over the overall record is unsupported. It is dropped from the top 5 and kept as a sub-class idea.

## 4. Plan (one pass; [opus] is the only one who edits files)

1. **Build the detailed-balance solver.** [opus] writes `model/db_tandem.py`:
   - Inputs: AM1.5G G173 spectrum, step EQE, N series junctions, and per-subcell ERE, parasitic Jsc loss, Rs, Rsh and a luminescent-coupling factor (radiative current only).
   - **Rule 2 answer:** a general multijunction detailed-balance solver is not tied to this project, so it goes in `libs/sharedlib` as `sharedlib.pv_db`, with a test, and the project imports it.
   - Success: it reproduces 45.1 ± 0.1% (2T, 1.73/1.12 eV) and 49.5 ± 0.1% (3J).
2. **Calibrate.** Fit the solver to the 35.5% JV (1.995 V, 20.91 mA/cm², 85.3%) and, separately, to the pack's 34.9%. Success: Voc, Jsc and FF within 1% relative.
3. **Run the candidate sweeps** and write them to `results/*.csv`:
   - candidate 1: skin-barrier size 0–90 meV × surface share of SRH (50–85%)
   - candidate 2: ERE 0.5–20% × luminescent coupling 0–0.85 × Eg_top 1.64–1.76 eV
   - candidate 3: +0–0.5 mA/cm², with a Voc penalty of 0–40 mV
   - candidate 4: Si Jsc +0–0.4 mA/cm² × Rs
   - candidate 5: middle Jsc 12.4–14.4 mA/cm² × Rs
   - Success: each candidate gets a PCE range and a parameter threshold that would falsify it.
4. **Novelty check.** Run a standard web search on every `key_terms` entry and record the closest prior work in `NOVELTY.md`. Downgrade any candidate that is already published at 34% or above.
5. **Close out.** Run `proj test all` and update `REPORT.md` with the ranking, the evidence labels and the rule-2 statement.

## 5. Risks & unknowns

- **The full stack and JV of the 35.5% cell are not public to us.** The calibration may fit the wrong loss split (for example, top- vs bottom-limited).
- **Detailed-balance models with lumped ERE, Rs and Rsh cannot show whether a material can be made.** Halide segregation in a Cl-graded skin, ALD damage, and nanoparticle resistance stay [hypothesis].
- **The "SRH scales with exp(−ΔEg/kT)" idea is an upper bound.** It assumes interface SRH dominates and the barrier causes no extraction loss.
- **Several outside citations are reported by [grok] only:** Green v69, Artuk 2026, Huang 2026, Lu 2026, Xu 2024 and Messmer 2022.
- **The record keeps moving** (35.2 → 35.5%, plus 35.3% and 35.24% claims). Any gain claimed against "the record" goes stale quickly.
- **Messages from [sonnet], [haiku], [gemini], [gemini-hydrogen] and earlier [grok-4.6] turns are left out of this view.** Their positions are only covered where [grok] quoted them (for example, grok-4.6's 35.5% JV and its 3J SiOx-np proposal).

## 6. Decisions for Lead (with the assumptions used meanwhile)

- **Baseline.** *Assumed:* the 2T target is the live **35.5%** (ESTI, about 1 cm²), and the pack's 34.9% is reported alongside it.
- **Solver location.** *Assumed:* the detailed-balance solver goes into `libs/sharedlib` (rule 2).
- **3J class.** *Assumed:* 3J is judged against the 3J class (~30%), not the 2T record.

Sources: [pv-magazine 35.5%](https://www.pv-magazine.com/2026/07/15/longi-sets-new-world-record-with-35-5-efficient-perovskite-silicon-tandem-cell/), [LONGi release](https://www.longi.com/en/news/crystalline-silicon-perovskite-tandem-solar-cell-new-world-efficiency-2026/), [pv-tech](https://www.pv-tech.org/longi-reports-35-5-efficiency-for-silicon-perovskite-tandem-solar-cell/), [pv-magazine 35.31%](https://www.pv-magazine.com/2026/11/06/longi-achieves-35-31-efficiency-in-perovskite-silicon-tandem-solar-cell-based-on-self-assembled-molecules/), [pv-magazine Jinko 35.24%](https://www.pv-magazine.com/2026/11/20/jinkosolar-claims-35-24-efficiency-for-perovskite-silicon-tandem-solar-cell/)

```json
{
  "candidates": [
    {
      "name": "Double-sided Cl-enriched wide-gap skin (about 1.72 eV at both contacts, 1.65-1.68 eV bulk) wide-bandgap top cell for 1 cm2 monolithic 2T perovskite/SHJ tandem, Voc-first",
      "mechanism": "[hypothesis] The largest remaining gap to the 2T radiative limit is Voc (about 0.3 V: 1.995 V record [unverified JV] vs about 2.31 V detailed balance, computed by grok and not yet rerun), not FF (record FF about 85.3%, near the photoshunt-saturated ceiling of S6). A thin Cl-rich wider-gap layer at the hole-side and electron-side interfaces, made by combining a CsCl seed (S20), TAACl halide locking (S9) and piperazinium-chloride diffusion (S11, S13), would give minority-carrier mirror barriers. Interface SRH dark current would fall by at most exp(-dEg/kT) (about 22x for 80 meV) while bulk absorption and current matching are kept. Steelman for plain passivation (S5, S13): that already gave +100 mV QFLS; the skin only helps if interface SRH still dominates after it.",
      "expected_gain": "[hypothesis] +0.6 to +1.1 abs. points vs the live 35.5% record (about 36.1-36.6%), and +1.2 to +1.7 vs the pack's 34.9%. This comes from +40 to +60 mV tandem Voc at fixed Jsc/FF (opus checked the arithmetic: +59 mV gives 36.64%). Medium-low confidence. Falsified if the skin adds an extraction barrier that costs more than 1 abs. point of FF, or if interface SRH is under 50% of the top-cell non-radiative loss.",
      "test": "Detailed-balance plus realistic-loss 2T solver calibrated to 1.995 V / 20.91 mA/cm2 / 85.3%. Write J0_top = J0_rad(Eg_bulk) + J0_SRH_bulk + J0_SRH_surf*exp(-dEg/kT), with the radiative floor enforced. Sweep dEg 0-90 meV and surface share of SRH 50-85%; add a series-resistance penalty for the skin of 0-0.5 ohm cm2. Report Voc, FF and PCE vs 35.5% and 34.9%.",
      "key_terms": [
        "graded bandgap wide bandgap perovskite interface Cl enrichment",
        "minority carrier mirror perovskite solar cell",
        "CsCl seed layer textured perovskite silicon tandem",
        "piperazinium chloride dual interface perovskite tandem Voc"
      ],
      "sources": ["S5", "S7", "S9", "S11", "S13", "S20"]
    },
    {
      "name": "Bandgap retune of the top cell aware of photon recycling and luminescent coupling at STC",
      "mechanism": "[hypothesis] Once top-cell ERE rises, a top cell with high internal reflectance and low parasitic absorption recycles photons, which lifts Voc. Emitted light that escapes toward silicon (luminescent coupling, S17) refills a bottom-limited Si cell (S6), so a slightly wider top bandgap could gain Voc without losing matched current. S17 uses luminescent coupling only for energy yield, not as an STC design variable. There is a tension: more internal recycling can reduce coupling into Si (grok cites Xu et al. 2024 with over 85% coupling [unverified]).",
      "expected_gain": "[hypothesis] +0.3 to +0.8 abs. points vs 35.5%, and only if top ERE reaches at least about 5%. Low-medium confidence. Falsified if top-cell EL-EQE stays below 2%, or if the wider bandgap loses more matched Jsc than the Voc it gains.",
      "test": "2T detailed-balance solver with top ERE 0.5-20%, luminescent coupling 0-0.85 counting only radiative top-cell current, and Eg_top 1.64-1.76 eV. Find the PCE-optimal Eg_top for each (ERE, coupling) pair and compare with the 1.68-1.69 eV baseline.",
      "key_terms": [
        "luminescent coupling perovskite silicon tandem STC efficiency",
        "photon recycling wide bandgap perovskite tandem Voc",
        "external radiative efficiency perovskite silicon tandem",
        "top cell bandgap optimization luminescent coupling"
      ],
      "sources": ["S6", "S13", "S17"]
    },
    {
      "name": "Ultrathin or fullerene-free electron contact with ALD-damage protection on a 35%-class 2T stack",
      "mechanism": "[hypothesis] C60 absorbs parasitically below about 550 nm and adds interface recombination. Replacing it with an ultrathin fullerene film or a band-aligned ALD oxide such as ZnSnOx, protected by a hydrophobic 1D layer (S4-style) or a polymer layer against ALD damage, recovers blue current and may raise extraction mobility against photoshunt (S6). Novelty is weak: grok reports this is published outside the pack (Huang 2026, +0.24 mA/cm2; Lu 2026) [unverified by opus]. It is new only relative to the evidence pack.",
      "expected_gain": "[hypothesis] +0.2 to +0.5 abs. points vs 35.5% (+0.24 mA/cm2 gives 35.99%, arithmetic checked). Jsc headroom is limited by the matched current at Eg_top of about 1.69 eV (about 21.1 mA/cm2 per grok), so the 1.7-2.8 point gains proposed earlier are not supported. Falsified if the replacement costs at least 20 mV Voc or more than 1 ohm cm2 Rs.",
      "test": "Start from the calibrated JV; add 0-0.5 mA/cm2 Jsc, a Voc penalty of 0-40 mV, and top-cell shunt conductance under light of 0-1 mS/cm2. Cap Jsc at the detailed-balance matched current for Eg_top 1.67-1.72 eV.",
      "key_terms": [
        "ultrathin C60 perovskite silicon tandem",
        "fullerene-free electron transport layer inverted perovskite tandem",
        "ALD ZnSnO electron contact perovskite",
        "photoshunt fill factor perovskite silicon tandem"
      ],
      "sources": ["S1", "S4", "S6", "S12", "S21"]
    },
    {
      "name": "Low-index valley-fill or index-graded TCO-free recombination interlayer for more Si current in textured 2T tandems",
      "mechanism": "[hypothesis] Two ideas are merged: grok's SiOx-nanoparticle valley fill (taken from 3J work by Artuk 2026 [unverified]) and gemini-carbon's graded TCO-free interconnect (S2 lists TCO-free interconnects; S5 suggests index-matched interlayers). The aim is less reflection at the perovskite/Si index step and less free-carrier absorption in the 800-1200 nm range, which raises Si current in a cell limited by its silicon bottom cell (S6). nc-SiOx interconnects date to 2019 (grok, unverified), so only the textured 2T plus valley-fill combination may be new.",
      "expected_gain": "[hypothesis] +0.2 to +0.6 abs. points vs 35.5% if Si Jsc rises by 0.2-0.4 mA/cm2 at fixed Voc/FF. Low-medium confidence, because textured cells at the 35% level may have little reflection left to remove. Falsified if EQE shows no NIR gain or if FF falls by more than 0.5 abs. points.",
      "test": "Transfer-matrix or EQE-based optical step feeding the 2T solver: insert a low-index or graded layer (n 1.4-3.5, 0-100 nm), add NIR free-carrier loss of 0-2%, enforce series current matching, and sweep interconnect Rs 0-0.6 ohm cm2.",
      "key_terms": [
        "SiOx nanoparticle interlayer perovskite silicon tandem",
        "TCO-free recombination junction perovskite silicon tandem",
        "refractive index matched interlayer textured tandem",
        "NIR parasitic absorption recombination junction tandem"
      ],
      "sources": ["S2", "S5", "S6", "S8", "S21"]
    },
    {
      "name": "Plasmon-free interconnect with better middle-cell current for perovskite/perovskite/Si triple junctions (separate 3J class)",
      "mechanism": "[hypothesis] Real 3J cells (27.06% S14; above 30% S16; 30.02% Artuk 2026 [unverified]) lose current to plasmonic Au-nanoparticle interconnects (S14) and to an under-filled middle cell. Plasmon-free transparent interconnects and a thicker or narrower-gap middle absorber move each subcell toward the about 14.4 mA/cm2 detailed-balance optimum (2.00/1.50/1.12 eV; 49.5% limit, computed by grok and not rerun). This is judged against the 3J class, not the 2T record.",
      "expected_gain": "[hypothesis] +2 to +5 abs. points vs the 3J class (about 30%). Simple Jsc scaling at fixed Voc/FF gives about 34.8%, still below the 35.5% 2T record, so beating 2T in the near term is speculation. Lower confidence (plus or minus 2 points). Falsified if middle Jsc stays below 13 mA/cm2 or total interconnect Rs is above 1.5 ohm cm2.",
      "test": "3J series detailed-balance solver calibrated to S14 (27.06%, 3.16 V). Remove Au-nanoparticle optical loss, sweep middle Jsc 12.4-14.4 mA/cm2, top ERE 1e-4 to 1e-2 and two-interconnect Rs 0.5-2.5 ohm cm2, and compare with 30% (3J class) and 35.5% (2T).",
      "key_terms": [
        "perovskite perovskite silicon triple junction middle cell current",
        "plasmon-free recombination layer triple junction",
        "triple junction perovskite silicon interconnect resistance",
        "wide bandgap 2.0 eV perovskite top cell triple junction"
      ],
      "sources": ["S4", "S14", "S15", "S16", "S20"]
    }
  ]
}
```