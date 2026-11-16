# Mulberry OKF Collection Review

- **Score:** 86/100 (`8/9/12/5/9/13/8/4/9/9` across `I/S/F/C/Q/T/D/G/O/N`)
- **Scope walked:** [mulberry.md](../../../skills/steelthumb-almanac/references/crops/mulberry.md), [establish-mulberry.md](../../../skills/steelthumb-almanac/references/procedures/establish-mulberry.md), [prune-mulberry.md](../../../skills/steelthumb-almanac/references/procedures/prune-mulberry.md), [harvest-mulberry.md](../../../skills/steelthumb-almanac/references/procedures/harvest-mulberry.md), and [mulberry-research.md](../../../skills/steelthumb-almanac/references/sources/mulberry-research.md).

## Narrative walk

The mulberry bundle grounds all three cultivated fruiting species (*Morus alba*, *Morus rubra*, and *Morus nigra*) alongside cold-hardy hybrids (`'Illinois Everbearing'`) and compact container forms (`'Charlotte Russe'`, `'Pendula'`) using verified USDA GRIN, RHS, U.S. Land Grant extension (NC State, UConn, Purdue, UAEX, NMSU, MOFGA), and peer-reviewed pathology/clinical literature (`PMC8057602`, Europe PMC `PMC12858321`).

Practitioner utility is strongest in four high-consequence workflows:
1. **Species & siting guardrails:** Distinguishes invasive bird-spread *M. alba* (hybridizing asymmetrically with native *M. rubra*) from native or sterile/compact selections, and places standard 25–30 ft spaced trees clear of hardscape due to anthocyanin staining while offering >=50 cm John Innes No. 3 pot culture for `'Charlotte Russe'`.
2. **Bleeding-safe dormant pruning:** Aligns maritime UK (autumn–mid-winter) and U.S. wetwood-prevention (November–February) windows, prohibits moisture-trapping wound sealants, and documents 1:9 bleach/alcohol tool sanitation on cankers.
3. **Diagnostic & sanitation triage:** Gives an unambiguous visual check distinguishing popcorn disease (*Ciboria carunculoides*, fruit-only swollen whitish-green sclerotia, severe in *M. alba* and hybrids) from wetwood/slime flux, backed by strict mummy removal without composting.
4. **Latex sap, PPD, and unripe-fruit safety:** Preserves NC State's *M. alba* vs. *M. rubra* dermatitis distinction alongside clinical furocoumarin/UVA phytophotodermatitis evidence (`PMC12858321`) and tarp-shake harvest sorting to exclude low-severity toxic green berries.

## 10-Dimension Rubric Table

| Dim | Dimension | Score / Max | Notes |
| :--- | :--- | :---: | :--- |
| **I** | Identity & Taxonomy | 8/10 | *M. alba*, *M. rubra*, *M. nigra*, `'Illinois Everbearing'`, and `'Charlotte Russe'` cleanly separated via GRIN, RHS, and NCSU; minor taxonomic ambiguity remains around nursery `'Charlotte Russe'` (*M. rotundiloba* vs. dwarf *M. alba* parentage). |
| **S** | Source Quality | 9/10 | 14 primary HTTP 200 institutional, botanical, extension, and peer-reviewed OA sources with zero blogs or unverified redirects. |
| **F** | Factual Accuracy & Units | 12/15 | Verified quantities for tree spacing (25–30 ft), container diameter (>=50 cm), mulch radius (2 ft), bush clear stem (70–90 cm), time-to-fruit (8 yr *M. nigra*), and harvest window (2–4 wk); exact pH numerical bounds left qualitative where extensions gave `"pH adaptable"`. |
| **C** | Conflict Preservation | 5/5 | Explicitly preserves NCSU *M. alba* vs. *M. rubra* dermatitis trait disagreement alongside UVA PPD clinical literature, and scopes RHS vs. NMSU dormant pruning windows. |
| **Q** | Quick-Reference Completeness | 9/10 | All 8 seed-packet table fields populated with actionable cultivar, spacing, symptom-check, harvest, and safety takeaways. |
| **T** | Task & Procedure Actionability | 13/15 | Three dedicated procedures cleanly separate establishment/paving setback, bleeding-safe pruning & PPD PPE, and tarp-shake harvesting & mummy exclusion. |
| **D** | Diagnostics & Risk Guardrails | 8/10 | Concrete popcorn disease fruit-vs-foliage check, no-compost mummy disposal, wetwood vs. clean bleed check, unripe berry exclusion, and UVA PPD delay warning. |
| **G** | Actionable Gaps | 4/5 | Explicit cultivar nutrition/N rates and postharvest chilled shelf-life gaps logged with decision impact and next evidence path. |
| **O** | OKF Format & Schema | 9/10 | Valid OKF v0.2 frontmatter, quoted `'0.2'`, matched `<a id>` claim anchors, finite `quantity` fields, and `applies_to` links. |
| **N** | Navigation & Citations | 9/10 | Symmetric relative links across crop hub, 3 procedures, and research catalog, with 1:1 `sources[]`, inline `[^id]`, and footnote definitions. |

## Actionable Gaps & Next Evidence

- **Chilled postharvest shelf-life (days at 0–4 °C) -> affected decision: cold-chain storage window between tarp-shake harvest and processing/fresh sale -> next evidence:** Inspect USDA ARS Postharvest Manual / extension berry cooling trials for fresh *Morus* respiration and mold onset thresholds.
- **Recommended orchard nitrogen bounds -> affected decision: balancing shoot vigor vs. brittle limbs and bacterial canker susceptibility -> next evidence:** Inspect peer-reviewed fruit mulberry fertigation trials before encoding numeric g/tree or kg/ha N rates.

## Validation

Ran `audit_crop.py mulberry` after authoring (see command output in build log).
