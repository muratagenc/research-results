I'll start from the brief and the files the debate cited, then check the record numbers before writing the synthesis.

The project folder only has `BRIEF.md`. Next I’ll check the world files and the record sources the debate treated as verified.

The schema and gain-floor rules are in this repo. I’ll now check the efficiency-table sources the debate quoted, and whether those earlier file citations hold.

Green Version 69 is on the publisher site. I’ll read the tables themselves and check the remaining record claims, including the NLR chart and the single-junction rows.

**Synthesis (plan step).** This run has not simulated a cell. The plan folder still holds only `BRIEF.md`. I re-checked the world schema, the local `world_cmd`, Green tables Version 69, and the NLR chart CSVs before writing this.

## 1. Done so far

**This run.** `runs/20261230-005545-find-a-new-high-efficiency-solar-cell-ma/manifest.json:6-13` shows `"steps": {}` and `"team_calls": 0`. The plan folder contains only `BRIEF.md`. No candidate, world config, or PCE number has been computed in this run.

**Checked in the researcher2 tree (this turn).**
- `researcher/world.py:13-25` documents world `"solar.cell"`: 1 or 2 junctions, `eg_ev` or `"Si"`, `ere`, `absorbed_fraction`, reflectance, parasitic absorption, `r_s_ohm_cm2`, `r_sh_ohm_cm2`, STC AM1.5G 1000 W/m² at 25 °C. It returns efficiency, Voc, Jsc, FF. It leaves out drift-diffusion, luminescent coupling, Urbach tails, Auger/SRH-specific temperature dependence, and degradation.
- `researcher/world.py:70-74` counts a candidate as better in the world only if gain `> max(2e, min_gain)`, with default `min_gain` 0.5 points (`config.json:15`).
- Public `config.json:13` has `"world_cmd": null`. Local `~/.config/researcher2/config.json:5-8` sets `world_cmd` to `~/.local/bin/ai-simworld` and `world_name` `"solar.cell"`. `researcher/pipeline.py:118-120` then tests candidates in that world instead of a team-written `model.py`.
- `BOARD.md:30-33` records that the v1 solar study ended `AUDIT_FAILED` because the baseline was the superseded 34.85% record (current 35.5%) and a candidate was modeled with zero cost.

**Checked literature (this turn).**
- Green et al., *Solar cell efficiency tables: Version 69*, *Joule* (published online 1 Dec 2026), DOI [10.1016/j.joule.2026.102753](https://doi.org/10.1016/j.joule.2026.102753). Tables read from the publisher PDF/HTML.
- NLR Best Research-Cell data: [CSV 17 Jul 2026](https://www.nlr.gov/docs/libraries/pv/interactive-cell-efficiency-chart/cell-efficiency-data-table-7-17-26.csv) and [CSV 29 Oct 2026](https://www.nlr.gov/docs/libraries/pv/interactive-cell-efficiency-chart/cell-efficiency-data-table-10-29-26.csv). Chart page last updated 15 Dec 2026: [https://www.nlr.gov/pv/cell-efficiency](https://www.nlr.gov/pv/cell-efficiency).

**Claimed earlier, not re-opened here.** `[grok]` cited `ai_simworld/worlds.py:24` (SQ PASS at 33.77%, 1.34 eV) and `calibration/STATUS.md:7` (PTC/STC field-power FAIL). Those files sit in another project. House rules bar reading them from researcher2. Treat those two citations as `[unverified]` in this synthesis. `[opus]` cited commit `7e23032` for the gain floor; I did not inspect git history this turn `[unverified]`. The gain-floor rule itself is in `researcher/world.py:70`.

No member ran a Shockley–Queisser integral, a tandem current-match sweep, or an `ai-simworld eval` in this debate.

## 2. Established

**Task constraints (checked).** `BRIEF.md:8-12` asks for one metric, 3–6 English queries, `simulatable` true only if a small stdlib offline Python model can compare a candidate with the best known approach in a physically meaningful way, and a 1–2 sentence `test_idea`. `BRIEF.md:4` asks for a material or structure that could beat today’s best reported PCE **for its class**, then a test in ai-simworld.

**World scope (checked).** The live schema allows only 1-junction cells and 2-terminal tandems (`researcher/world.py:14-15`). Triple junctions, 4-terminal stacks, transfer-matrix `n,k` optics, and degradation sit outside that schema (`researcher/world.py:23-25`).

**Independently confirmed 1-sun AM1.5G records (checked this turn).** Green Version 69, 25 °C, global AM1.5:

| Class (Green rule) | PCE | Area | Source row |
|---|---|---|---|
| Perovskite/Si 2T | 35.5 ± 1.1% | 1.003 cm² da | Table 4, LONGi, ESTI 4/26 |
| Si crystalline | 28.3 ± 0.5% | 139.76 cm² da | Table 1, LONGi HTBC, ISFH 5/26 |
| Perovskite ≥1 cm² | 26.9 ± 0.8% | 1.017 cm² da | Table 1, Soochow/UNSW/BaimaLake, NPVM 3/25 |
| All-perovskite 2T ≥1 cm² | 29.6 ± 0.7% | 1.074 cm² da | Table 4, NanjingU/Renshine, JET 4/25 |
| Organic ≥1 cm² | 19.4 ± 0.4% | 1.003 cm² da | Table 1, HyperPV, NPVM 9/25 |
| CZTSSe ≥1 cm² | 14.8 ± 0.3% | 1.011 cm² da | Table 1, IoP/CAS, NPVM 6/26 |
| CIGS ≥1 cm² | 23.35 ± 0.5% | 1.043 cm² da | Table 1, Solar Frontier, AIST 11/18 |
| CdTe ≥1 cm² | 21.0 ± 0.4% | 1.0623 cm² ap | Table 1, First Solar, Newport 8/14 |

Green Table 2 / Table 4 notable exceptions (confirmed, **not** class records): perovskite 28.0 ± 0.6% at 0.051 cm² (HainanU); all-perovskite 30.1 ± 0.8% at 0.0493 cm²; organic 20.1 ± 0.4% at 0.107 cm²; CZTSSe 16.6 ± 0.4% at 0.228 cm²; CdTe 23.1 ± 0.3% at 0.4507 cm²; Sb₂(S,Se)₃ 10.1 ± 0.4% at 0.0552 cm².

**NLR chart vs Green (checked).** The 29 Oct 2026 CSV lists record 00567: perovskite/Si 35.5%, 1.003 cm² da, ESTI, matching Green Table 4. The 17 Jul 2026 CSV still ends the perovskite/Si series at 00561, 35.2%. `[grok-4.6]`’s 35.2% / 28.1% / 30.1% figures match that July table (00561, 00559, 00544). They are older than Green v69 / the October CSV, and 30.1% is a 0.04934 cm² cell.

**NLR CSV inconsistency (checked).** Record 00564 stores 26.3% with Voc 0.7472 V, Jsc 43.36 mA/cm², FF 87.3%, area 139.76 cm². The product \(0.7472 \times 43.36 \times 0.873 = 28.28\%\), which matches Green’s 28.3 ± 0.5%, not 26.3%. Use Green v69 for the Si class record. Record 00559 stores Voc as 747.5 (unit error in the CSV); its combined efficiency is 28.1%.

**Venue history (checked).** Version 67: Green et al., *Prog. Photovolt.* 34(4):482–496 (2026), DOI [10.1002/pip.70068](https://doi.org/10.1002/pip.70068). Version 68: *Joule* 10(7):102494, DOI [10.1016/j.joule.2026.102494](https://doi.org/10.1016/j.joule.2026.102494). Version 69 is also in *Joule*. `[gemini-carbon]` was right that a *Progress in Photovoltaics*-only query misses 68 and 69.

**Physics that the team can treat as established without a new calculation.** 1-sun PCE is \(P_\mathrm{max}/P_\mathrm{in}\) under AM1.5G, 1000 W/m², 25 °C. A detailed-balance model maps bandgap, absorption, and radiative efficiency onto Voc/Jsc/FF. Non-radiative loss enters as \(\Delta V_\mathrm{oc} = (kT/q)\ln(1/\mathrm{ERE})\). A 2T tandem is current-limited by the weaker subcell. These relations support screening. They do not predict defect chemistry of an unmeasured crystal.

**What a stdlib model can and cannot do (team agreement on the limit, even where `simulatable` splits).** Every member who discussed simulation said a cheap model cannot invent SRH lifetimes, ion migration, or certified stability. `[sonnet]`, `[opus]`, `[gemini]`, `[gemini-carbon]`, `[qwen]`, `[grok-4.6]`, and `[grok]` still called that screening physically meaningful if inputs come from papers. `[gemini-hydrogen]` treated the same limit as grounds for `simulatable: false`.

## 3. Disputed

**D1. Metric: raw PCE (%) vs same-class ΔPCE (percentage points).**
- Raw PCE, higher better: `[haiku]`, `[grok-4.6]`, `[gemini-hydrogen]`, `[gemini]`, `[gemini-carbon]`, `[qwen]`. Strongest case: the goal names “power conversion efficiency”; certified tables report PCE in %; a single class lock (tandem) makes raw PCE comparable.
- Same-class ΔPCE, percentage points, higher better: `[sonnet]`, `[opus]`, `[grok]`. Strongest case: “for its class” (`BRIEF.md:4`) plus a world with calibration offset (`researcher/world.py:5-6`, `70-74`). Ranking a 35.5% tandem against a 26.9% perovskite on raw PCE would pick the tandem even if the perovskite closed more of its own gap.
- Settling evidence: a written class rule for the SOTA step, plus one world run of baseline and candidate under the same STC config. Until then, both metrics can be computed; only one can be the ranking number.

**D2. Lock the study to one class (2T perovskite/Si) vs keep class-relative ranking.**
- Lock: `[gemini]`, `[gemini-carbon]`, `[qwen]`, and `[gemini-hydrogen]` (fixed class). Strongest case: one scalar, one area rule, largest remaining 1-sun headroom among world-legal 2J stacks. `[grok-4.6]` hypothesized the same headroom without locking the metric string.
- Keep class-relative: `[sonnet]`, `[opus]`, `[grok]`. Strongest case: the goal is class-wise; CZTSSe, organic, and single-junction perovskite have different bars (14.8%, 19.4%, 26.9% under Green ≥1 cm²).
- Settling evidence: Lead’s choice of scope. The world can run either a locked tandem study or several class baselines, one class at a time.

**D3. Chart flags vs Green ≥1 cm² class records.**
- NLR chart flags include small-area cells: 28.0% perovskite (0.051 cm²), 30.1% all-perovskite tandem (0.04934 cm²), 16.6% CZTSSe (0.228 cm²), 20.1% organic (0.107 cm²). `[haiku]` and `[grok-4.6]` used chart-style bars.
- Green class records require ≥1 cm² for 1-sun cells. `[grok]` used those bars (26.9%, 29.6%, 14.8%).
- Settling evidence: already in the tables. The remaining choice is which inclusion rule the SOTA step follows. Green’s own text says notable exceptions “do not conform to requirements for recognition as a class record.”

**D4. `simulatable`: true vs false vs conditional.**
- `true`: `[sonnet]`, `[opus]`, `[grok-4.6]`, `[gemini]`, `[gemini-carbon]`, `[qwen]`, `[grok]`. Strongest case: `BRIEF.md:10-11` asks whether a small stdlib model can **compare** candidate and baseline in a physically meaningful way. Detailed balance plus ERE and Rs/Rsh does that for literature-parameterized 1J/2J stacks. Local config already points the later test at `solar.cell`.
- `false`: `[gemini-hydrogen]`. Strongest case: near-record gains of order 0.5–2 points depend on interfaces, defects, and stability that the model takes as inputs. A win would echo assumptions.
- Conditional: `[haiku]` — true only if the world actually runs detailed balance or drift-diffusion. Strongest case: a Python script that cannot see the real stack is a ranking proxy.
- Settling evidence: one `ai-simworld eval solar.cell` of a documented baseline, plus a check that returned PCE, Voc, Jsc, and FF move in the right direction when `ere` or `eg_ev` changes. Drift-diffusion is outside the published schema (`researcher/world.py:23-24`), so requiring it would force `false` or a world extension.

**D5. How rich the test model should be.**
- Detailed balance with ERE, absorption fraction, Rs/Rsh: matches `world.py` and `[grok]` / `[opus]` / `[sonnet]`.
- Add TMM optics, Auger, Urbach, stability penalty: `[gemini]`, `[gemini-carbon]`, `[qwen]`, `[sonnet]` (stability). Strongest case: 2T current matching is spectrum- and optics-sensitive; unstable winners are scientifically empty.
- Counter: the world refuses unknown keys and omits degradation (`researcher/world.py:13`, `25`). A TMM/`scipy` model also violates the stdlib-only test path in `README.md:13-16` if `world_cmd` were unset. `[qwen]` suggested `scipy.optimize`; that is outside the stated stdlib limit.
- Settling evidence: the schema text, already checked. Extra physics needs a new world version, which this plan step cannot create.

**D6. Queries aimed at Version 68 vs Version 69; triple-junction vs 1–2 junction.**
- Include v68 / triple-junction: `[gemini-carbon]`, `[qwen]`, `[opus]`, `[sonnet]`, `[gemini]`.
- Target v69 and 1–2 junctions: `[grok]`. Strongest case: v69 is newer (Dec 2026 vs Jul 2026), and the world schema stops at 2 junctions.
- Settling evidence: Version 69 tables, already read. Triple-junction perovskite/Si/Si or all-perovskite 3J records were **not** found in the Version 69 Table 4 extract I read. `[qwen]`’s “all-perovskite >32%” remains `[unverified]`.

**D7. Secondary PCE/SQ ratio.** `[sonnet]` and `[haiku]` want PCE / SQ(Eg) reported beside the ranking metric. The schema allows only one metric. SQ(1.34 eV) ≈ 33.7% appears in `debate/worlds-design-draft.md:37` and in haiku’s memory; I did not recompute it this turn `[unverified]`.

## 4. Plan

One pass, plan-step only. No file writes in this folder until Lead or the researcher records consensus.

1. **Leader (`[grok]`) writes the consensus JSON** with 3–6 queries, `better: "higher"`, and `simulatable: true`, scoped as literature-parameterized 1J/2J detailed-balance screening. Success: JSON matches `BRIEF.md:16-54`, `test_idea` is 1–2 sentences, and every record number in the prose cites Green v69 or the NLR CSV.
2. **Adopt this ranking metric unless Lead overrides D1/D2:** same-class simulated PCE gain versus the Green v69 ≥1 cm² class record, both under AM1.5G STC, unit percentage points. State the assumption in the metric string. Keep raw PCE and, if the later world returns enough inputs, PCE/SQ as reported extras, not as the ranking key.
3. **Queries (6):**  
   `Solar cell efficiency tables Version 69 Joule 2026`  
   `perovskite silicon tandem certified efficiency 2026`  
   `single-junction perovskite certified efficiency 1 cm2 2025 2026`  
   `all-perovskite tandem certified efficiency 1 cm2`  
   `wide-bandgap perovskite Voc deficit passivation tandem`  
   `CZTSSe OR Sb2Se3 certified cell efficiency 2025 2026`  
   Success: later search hits Green/NLR 2026 records and at least one emerging-absorber class.
4. **`[sonnet]` / `[haiku]` check the JSON** against `BRIEF.md` (query count, sentence count, no invented records). Success: no 35.2%, 28.0%, 30.1%, or 16.6% used as a ≥1 cm² class bar.
5. **After the plan step, the SOTA step** quotes the baseline from a cited abstract or table, using Green ≥1 cm² unless Lead picks chart flags. Success: baseline equals 35.5% only if the chosen class is perovskite/Si; otherwise the matching Table 1/4 row.
6. **World test (later, not this text-only step):** one baseline config and one config per candidate in `solar.cell`. Every cost (`r_s_ohm_cm2`, absorption loss, reflection) explicit (`BOARD.md:33`, `pipeline.py:290-293`). Success: world baseline within `world_calib_max` 2.0 points of the reported record (`config.json:16`); candidate counted better only above `max(2e, 0.5)` points (`world.py:70`).
7. **Do not treat a world win as a certified record.** Label outputs as in-world screening with literature inputs.

## 5. Risks & unknowns

- **World calibration at STC is not re-measured in this run.** `[grok]`’s 33.77% SQ PASS and PTC FAIL remain `[unverified]` here. If STC calibration error exceeds 2.0 points, `world.py:67-69` returns `UNCALIBRATED`.
- **NLR CSV vs Green.** 00564’s 26.3% disagrees with its own IV product and with Green 28.3%. Chart HIT flags at 28.1% (00559, 00562) also differ from Green’s 28.3% crystalline-Si row. Using the wrong source moves the Si bar by ~0.2–2 points.
- **Area mixing.** Chart flags 28.0% / 30.1% / 16.6% / 20.1% are real certified cells and still fail Green’s ≥1 cm² class-record rule.
- **Uncertainty on the tandem record is large:** 35.5 ± 1.1% (Green Table 4). A 0.5–1.0 point “win” can sit inside the certified uncertainty.
- **Circular inputs.** ERE, absorbed fraction, and Rs must come from 2023–2026 measurements. Invented values can manufacture a gain. The world cannot check that provenance.
- **Out of scope physics.** Stability, ion migration, 3J stacks, and TMM optics are scientifically relevant and absent from `solar.cell`. A high in-world PCE can still be an unstable or optically implausible device.
- **5778 K blackbody vs ASTM G173.** `[opus]` estimated a ~2 point SQ shift. I did not recompute that `[unverified]`. If the world spectrum is a blackbody, tandem current matching can move by more than the 0.5 point gain floor.
- **SOTA pipeline picks one best value** (`pipeline.py:279`). A class-relative metric still needs the SOTA step to name the class; otherwise the baseline defaults to the global 1-sun maximum (perovskite/Si 35.5%).
- **Public vs local config.** `config.json:13` has `world_cmd: null`; the local override enables the world. A run that ignored the local file would fall back to a team-written stdlib model (`pipeline.py:121-124`).

What would change my mind on `simulatable: true`: a world eval that cannot reproduce a documented STC baseline within 2 points, or a Lead ruling that only de novo materials with no measured Eg/ERE/optics count as candidates. What would change my mind on ΔPCE: a Lead ruling that the study is locked to one class, in which case raw PCE (%) is enough.

## 6. Questions for Lead

1. Should class records follow Green’s ≥1 cm² rule, or NLR chart flags that include sub-cm² cells (28.0% perovskite, 30.1% all-perovskite tandem)?
2. Should this study stay class-relative, or lock to one class (default candidate: 2T perovskite/Si, 35.5%)?
3. Is the ranking number same-class ΔPCE in percentage points, or raw PCE in %?
4. May triple-junction and stability-first candidates stay in the literature search even though `solar.cell` cannot simulate them?
5. If the world STC calibration error is above 2.0 points, should the run stop as `UNCALIBRATED`, or should the team be allowed to fall back to a stdlib model?

[researcher: JSON taken from qwen (medoid of 6 member answers; the consensus had no JSON)]