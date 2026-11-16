# Jackfruit — Wave 3 Quality Review

- **Crop:** Jackfruit (*Artocarpus heterophyllus* Lam.)
- **Cluster:** `w3-c4-artocarpus-durian-enset`
- **Status:** `draft` (OKF v0.2)
- **Files authored:**
  - `skills/steelthumb-almanac/references/crops/jackfruit.md`
  - `skills/steelthumb-almanac/references/procedures/establish-jackfruit.md`
  - `skills/steelthumb-almanac/references/procedures/harvest-jackfruit.md`
  - `skills/steelthumb-almanac/references/sources/jackfruit-research.md`

## Task Walk & Authoring Decisions

1. **Cauliflorous habit & taproot-sensitive establishment:** Anchored *Artocarpus heterophyllus* in USDA GRIN, Elevitch & Manner (2006), UH-CTAHR `F_N-19`, STFC Queensland, and Morton (1965). Separated tender young-twig male spikes from cauliflorous trunk/main-scaffold female syncarps (`4.5–30+ kg`), preserving direct-seeding vs `<3–4 month` (`~20 cm`) outplanting rules to prevent irreversible taproot coiling, plus topping height (`3–5 m`) and spacing (`7.5–12 m` vs `4.6–7.6 × 6.1–7.6 m`).
2. **Immature green vegetable vs golden dessert harvest:** Clearly distinguished early savory picking (`~2–3 months` for curries/brining) from sweet dessert fruit (`90–180 days`) requiring `>=2` concurrent physical cues (skin yellowing, flattened/widened thumb-yielding spines, yellow last peduncle leaf, hollow dull tap sound). Preserved mid-morning to late-afternoon cutting and rope lowering for heavy syncarps.
3. **Resinous latex cleanup & safe seed cooking:** Integrated practical cooking-oil (`coconut`/`olive`/vegetable oil) coating on blades, hands, and cutting boards, surgical gloves, optional `3` pre-cut drain slits, core excision, *Rhizopus artocarpi* male-spike sanitation (`PD-29`), `11–13 °C` (`3–6 wk`) cold storage, and sun-cracking/scoring/boiling seed husks prior to roasting.

## 10-Dimension Rubric Assessment

Rating string (`I/S/F/C/Q/T/D/G/O/N`, 0–4 scale): `4/4/4/3/4/4/4/4/4/4`

| Dim | Metric | Weight | Score (0–4) | Weighted | Assessment |
| --- | --- | --- | --- | --- | --- |
| **I** | Identity & Scope | 10% | 4 | 10.0 | Crisp *A. heterophyllus* scope (separated from *A. integer* and breadfruit) capturing cauliflorous habit and crisp vs soft groups. |
| **S** | Source Quality & Grounding | 10% | 4 | 10.0 | 6 authoritative HTTP-200 verified extension, Pacific agroforestry, FSHS, and regional horticultural sources covering full lifecycle. |
| **F** | Factual Accuracy & Precision | 15% | 4 | 15.0 | Exact environmental cutoffs (`0 °C`/`-2 °C`, `1–2 d` waterlogging), multi-cue ripeness checks, `11–13 °C` storage, and dual culinary harvest stages. |
| **C** | Coverage & Lifecycle Completeness | 5% | 3 | 3.75 | Covers propagation, topping, pollination, *Rhizopus* IPM, dual harvest, latex handling, storage, and seeds; lacks cultivar-by-cultivar freeze-limit benchmarks and formal fruit-load thinning equations. |
| **Q** | Actionability & Decision Readiness | 10% | 4 | 10.0 | Immediate hands-on checklists for outplanting age cutoff, spine/leaf/tap maturity test, rope lowering, and oil-coated knife splitting. |
| **T** | Safety, Diagnostics & Edge Cases | 15% | 4 | 15.0 | Covers *Rhizopus artocarpi* black-whisker male-spike diagnostics, `4.5–30+ kg` drop hazards, sticky latex fouling, and seed-husk burst prevention. |
| **D** | Documentation Transparency & Gaps | 10% | 4 | 10.0 | Explicitly logs cultivar cold-tolerance gaps and quantitative trunk-area thinning benchmarks. |
| **G** | Grounding in OKF Structure | 5% | 4 | 5.0 | Strict OKF v0.2 compliance (`'0.2'`, `draft`, `MIT`), finite `quantity` bounds, matching `<a id>` anchors and `[^source_id]` footnotes. |
| **O** | Organization & Navigation | 10% | 4 | 10.0 | Clean seed-packet Quick Reference table in `crops/jackfruit.md` linked strictly within bundle boundaries. |
| **N** | Narrative Clarity & Conciseness | 10% | 4 | 10.0 | High-signal horticultural prose with clear stage separation and practical kitchen/field workflow clarity. |

- **Weighted subtotal:** `98.75 / 100`
- **Release blockers:** None observed.

## Remaining Gaps & Next Evidence Target

- Side-by-side subtropical freeze/chilling tolerance trials comparing compact dessert clones (`'Black Gold'`, `'Gold Nugget'`, `'Dang Rasimi'`).
- Trunk cross-sectional thinning benchmarks to balance fruit size against biennial bearing.

## Validation Note

- Checked HTTP 200 status and extracted full text/PDF content for all 6 cited sources prior to authoring.
- Passed `audit_crop.py durian jackfruit breadfruit enset` (exit code `0`; `16` cached concepts checked) and passed `check_bundle.py` on an isolated temporary bundle containing all `16` Wave 3 cluster concepts (`durian`, `jackfruit`, `breadfruit`, `enset`; `73` claims, `72` local references).
