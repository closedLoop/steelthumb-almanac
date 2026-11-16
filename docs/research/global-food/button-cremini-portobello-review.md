# Global Food Research Review: Button, Cremini, and Portobello Mushroom (`button-cremini-portobello`)

## Rubric Scorecard (`I/S/F/C/Q/T/D/G/O/N`)

Scorecard summary: 10/10/14/4/10/14/9/0/10/9 (Total: **90 / 100**)

| Code | Dimension | Max | Score | Basis |
| --- | --- | --- | --- | --- |
| **I** | Identity, Biology & Fungi Separation | 10 | 10 | Explicitly separates *Agaricus bisporus* as cultivated basidiomycete fruiting bodies (not true plants); cleanly maps White/Off-White button vs Brown cremini vs open-gill portobello stages and strains. |
| **S** | Substrate, Chemistry & Biological Accuracy | 10 | 10 | Documents secondary-decomposer Phase I (`>155 F`) and Phase II pasteurization (`140 F` >=2 h) + conditioning (`120–128 F`) to `<0.05%` ammonia, gypsum buffering (`70–100 lb/ton`), and mandatory `pH 7.5` limed sphagnum peat casing. |
| **F** | Lifecycle & Procedure Completeness | 15 | 14 | Full establishment, spawn run (`75–77 F`, `>=95% RH`), casing + CAC/CI option, pinning (`60–66 F`, `1,000–2,500 ppm CO2`), care/IPM, steam-off sanitation, SMS aging, and harvest/postharvest; minor deduction for limited non-tunnel hobby pasteurization validation. |
| **C** | Conditions & Limits | 5 | 4 | Differentiates commercial bed/tunnel workflows vs pre-colonized kit blocks and organic vs chlorinated blotch irrigation; notes Penn State CO2 `1,000–2,500 ppm` vs parenthetical typo openly. |
| **Q** | Quantified Thresholds & Units | 10 | 10 | All temperature, time, moisture, N%, NH3%, pH, spawn rate, flush cycle, yield (`5.75 lb/sq ft`), and agaritine reduction values have explicit units and matching `quantity` structs. |
| **T** | Safety, Contaminants & Preparation | 15 | 14 | Covers *Listeria*/*Salmonella* peat casing COA & runoff separation, low-acid botulism pressure-canning rule, dry postharvest storage (`5–7 d` refrigerated vs `1–3 d` ambient), and phenylhydrazine agaritine reductions across cooking methods (`50–70%`); deduction only for unresolved human chronic dietary risk threshold. |
| **D** | Diagnostics & Troubleshooting | 10 | 9 | Side-by-side separation of *Verticillium/Lecanicillium* dry bubble (few/no amber drops, split stipes, gray fuzz) vs *Mycogone* wet bubble (amber drops) vs *Pseudomonas* blotch vs mummy vs *Trichoderma* Th4 vs LaFrance virus (`40M spores/hr`). |
| **G** | Community & Field Evidence | 5 | 0 | No real user-supplied Almanac `FieldReport` entries incorporated yet; none fabricated. |
| **O** | OKF Format & Evidence Traceability | 10 | 10 | Exact `ontology_version: '0.2'`, `status: draft`, `license: MIT`, clean `<a id="..."></a>` claim anchors, `sources[]` matched 1:1 with `[^source_id]` footnotes, and `applies_to` procedure relations. |
| **N** | Narrative Clarity & Decision Utility | 10 | 9 | Quick Reference Card, phase tolerances, and disease-triage table resolve day-to-day grower decisions rapidly; hobby home-kit vs Phase I/II split is easy to scan. |

## Narrative Walk

- **Crop hub ([`button-cremini-portobello.md`](../../../skills/steelthumb-almanac/references/crops/button-cremini-portobello.md)):** Grounds *Agaricus bisporus* as a secondary-decomposer fungus requiring microbially conditioned compost (`120–128 F` firefang conversion) and a non-nutritious `pH 7.5` sphagnum peat casing layer—never uncomposted sawdust/logs or sterile bare compost. Maps white button, brown cremini, and open-cap portobello clearly as strain/developmental choices rather than separate species.
- **Establishment ([`establish-button-cremini-portobello.md`](../../../skills/steelthumb-almanac/references/procedures/establish-button-cremini-portobello.md)):** Captures Phase I feedstock N (`1.5–1.9%`), gypsum flocculation (`70–100 lb/ton`), Phase II `140 F` pasteurization without `160 F` overheat damage, `<0.05%` ammonia gate, `75–77 F` spawn run (`14–21 days`), limed peat casing (with `5–7 day` CAC/CI acceleration), and the `60–66 F` / `1,000–2,500 ppm` CO2 pinning shift.
- **Care & Diagnostics ([`care-for-button-cremini-portobello.md`](../../../skills/steelthumb-almanac/references/procedures/care-for-button-cremini-portobello.md)):** Focuses on the exact `4–6 hour` wet-cap blotch threshold, dry-bubble spore splash (`60 drops -> 2 ft`), bubble vs wet-bubble exudate checks, Th4 green mold, LaFrance drumstick symptoms, `150 F` dual steam-off (`12 h` filled / `24 h` empty), and `>=6 months` SMS weathering.
- **Harvest & Preparation ([`harvest-button-cremini-portobello.md`](../../../skills/steelthumb-almanac/references/procedures/harvest-button-cremini-portobello.md)):** Pairs `24-hour` RES sizing and veil-tension picking with breathable cold storage (`5–7 days` refrigerated vs `1–3 days` ambient), NCHFP botulism canning/freezing rules, and analytical agaritine losses (`50%` boiled into broth + `20–25%` degraded; `34.3%` left after `5 min` oil fry).
- **Research bundle ([`button-cremini-portobello-research.md`](../../../skills/steelthumb-almanac/references/sources/button-cremini-portobello-research.md)):** Records every verified Penn State Extension and peer-reviewed source alongside transparent source notes (CO2 unit erratum, Celsius rounding, SMS salt data).

## Remaining Actionable Gaps

1. **Missing fact:** Small-batch non-tunnel Phase II pasteurization curves (`50–200 lb` insulated drum/tote yields and ammonia dissipation).
   - **Affected decision:** Whether home growers should compost/condition manure at micro-scale vs purchase pre-colonized Phase III blocks.
   - **Next evidence:** Controlled extension trials comparing small-scale aerated steam boxes against commercial tunnel Phase II/III substrate.
2. **Missing fact:** Strain-specific portobello pin-thinning density targets (pins per sq ft) and coir-peat casing blends (`EC` and *Verticillium* suppression).
   - **Affected decision:** Calibrating fresh air drop speed and casing blends when peat-free alternatives are substituted.
   - **Next evidence:** Primary commercial spawn-house manuals (e.g., Sylvan / Amycel technical bulletins) and peer-reviewed coir casing trials.
3. **Missing fact:** Real user field reports (`FieldReport` observations with cultivar/strain, substrate mix, and flush yields).
   - **Affected decision:** Validating small-scale indoor tent yields and contamination modes outside commercial Penn State houses.
   - **Next evidence:** Ingesting firsthand Almanac contributor grow logs once submitted.

## Validation Note

Validated after final edit with `python3 /home/gibson/.gemini/antigravity-cli/brain/29768381-aaf2-4d33-92d4-e38c67af8047/scratch/audit_crop.py button-cremini-portobello`, which exited `0` (`PASS: 1 crop collection(s) passed per-crop OKF, link, anchor, footnote, URL, and review checks (5 cached concepts checked).`). No shared repository files (`targets.csv`, `targets.md`, `index.md`, `README.md`) were modified.
