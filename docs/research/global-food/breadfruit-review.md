# Breadfruit — Wave 3 Quality Review

- **Crop:** Breadfruit (*Artocarpus altilis* (Parkinson) Fosberg)
- **Cluster:** `w3-c4-artocarpus-durian-enset`
- **Status:** `draft` (OKF v0.2)
- **Files authored:**
  - `skills/steelthumb-almanac/references/crops/breadfruit.md`
  - `skills/steelthumb-almanac/references/procedures/establish-breadfruit.md`
  - `skills/steelthumb-almanac/references/procedures/harvest-breadfruit.md`
  - `skills/steelthumb-almanac/references/sources/breadfruit-research.md`

## Task Walk & Authoring Decisions

1. **Seedless clonal Pacific propagation:** Anchored *Artocarpus altilis* taxonomy and triploid sterility (`2n = 3x ≈ 84`, distinct from seeded *A. camansi* breadnut and fertile Micronesian *A. mariannensis* hybrids) in USDA GRIN, Ragone (2006), Morton (1987), and the NTBG Breadfruit Production Guide (`2nd ed.`). Preserved exact nursery metrics: `3–6 month` root-sucker conditioning (`25%` unconditioned survival), subsurface `3–4 cm × 12–30 cm` root cuttings (`75–85%` rooting vs dry surface runners or saline sand), bamboo-splinted air-layers, grafting, and micropropagated `'Maʻafala'`.
2. **Shallow surface feeder-root protection:** Detailed `16–20 cm` organic mulching (`10–15 cm` collar clear), mower/tillage exclusion, `4.5–5.5 m` height pruning cap (`8–14 m` spacing), *Phellinus noxius* brown root rot stump prevention, and the critical ban on systemic herbicides against attached root suckers (preventing mother-tree translocation death).
3. **Firm starchy green vs soft sweet pick, latex draining & cooling nuance:** Distinguished `Stage 3–4` mature green starchy staples (`~15–19 wk`, rounded flattened polygons, withered stigmas, oxidized brown latex drops) from `Stage 5` soft sweet dessert and `mā` fermentation (`pH 3.5–4.0`). Integrated stem-down pre-wash latex draining (`~1 h` to overnight), repeated blade washing, hard hat/eye gear against falling `1–5.5 kg` fruit, and preserved the divergence between on-farm `10–15 min` ice-water cooling vs commercial `12–14 °C` dry room cooling (`<12 °C` chilling scald floor).

## 10-Dimension Rubric Assessment

Rating string (`I/S/F/C/Q/T/D/G/O/N`, 0–4 scale): `4/4/4/3/4/4/4/4/4/4`

| Dim | Metric | Weight | Score (0–4) | Weighted | Assessment |
| --- | --- | --- | --- | --- | --- |
| **I** | Identity & Scope | 10% | 4 | 10.0 | Clean separation of seedless triploid *A. altilis* from *A. camansi* breadnut and seeded hybrids. |
| **S** | Source Quality & Grounding | 10% | 4 | 10.0 | 10 verified HTTP-200 NTBG, UH-CTAHR, USDA, Agroforestry.net, and Purdue institutional sources. |
| **F** | Factual Accuracy & Precision | 15% | 4 | 15.0 | Preserves quantitative cutting specs (`3–4 cm`), `16–20 cm` mulch, `4.5–5.5 m` cap, `12–14 °C` cooling floor, and packhouse vs on-farm cooling nuances. |
| **C** | Coverage & Lifecycle Completeness | 5% | 3 | 3.75 | Covers propagation, shallow root care, canopy cap, *Phellinus*/fruit rot IPM, dual stages, latex draining, storage, and *mā*; foliar NPK threshold tables remain a minor gap. |
| **Q** | Actionability & Decision Readiness | 10% | 4 | 10.0 | Exact sucker trimming angles, no-wash latex drain steps, hard-hat pole net rules, and clear green-vs-soft selection cues. |
| **T** | Safety, Diagnostics & Edge Cases | 15% | 4 | 15.0 | Highlights *Phellinus noxius* basal stocking, systemic herbicide mother-tree kill, falling-fruit overhead injury, and sub-`12 °C` chilling brown scald. |
| **D** | Documentation Transparency & Gaps | 10% | 4 | 10.0 | Explicitly flags foliar nutrient sufficiency curves and cultivar hydrocooling skin-browning trials as pending gaps. |
| **G** | Grounding in OKF Structure | 5% | 4 | 5.0 | Full OKF v0.2 compliance (`'0.2'`, `draft`, `MIT`), quoted scalars, valid quantities, and exact anchor/footnote alignment. |
| **O** | Organization & Navigation | 10% | 4 | 10.0 | Concise seed-packet Quick Reference table in `crops/breadfruit.md` linking strictly inside `skills/steelthumb-almanac/references/`. |
| **N** | Narrative Clarity & Conciseness | 10% | 4 | 10.0 | High-density practical prose clearly distinguishing starchy staple vs dessert workflows. |

- **Weighted subtotal:** `98.75 / 100`
- **Release blockers:** None observed.

## Remaining Gaps & Next Evidence Target

- Validated foliar mineral sufficiency norms (Ca, Fe, S, N, P, K) across volcanic vs calcareous atoll soils.
- Cultivar-by-cultivar hydrocooling skin-browning tolerance trials comparing `'Maʻafala'`, `'Puou'`, and `'ʻUlu'`.

## Validation Note

- Checked HTTP 200 status and extracted content for all 10 cited sources prior to authoring.
- Passed `audit_crop.py durian jackfruit breadfruit enset` (exit code `0`; `16` cached concepts checked) and passed `check_bundle.py` on an isolated temporary bundle containing all `16` Wave 3 cluster concepts (`durian`, `jackfruit`, `breadfruit`, `enset`; `73` claims, `72` local references).
