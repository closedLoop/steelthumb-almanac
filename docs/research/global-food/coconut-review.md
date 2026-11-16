# Coconut

Wave 3 OKF v0.2 crop knowledge collection (`status: draft`) synthesized from USDA ARS GRIN-Global taxonomy (`id=11043`), Chan & Elevitch (2006) Pacific agroforestry manual, ICAR-CPCRI and Indian Coconut Development Board (CDB) production standards, UF/IFAS palm nutrition and vector publications, CAHFSA quarantine guidance, McCoy (1973) OTC antibiotic trials, Gurr et al. (2016) global Lethal Yellowing review, Haseena et al. (2010) tender coconut cold storage research, and FAO coconut rhinoceros beetle IPM.

## Coverage Walkthrough

- **Crop overview (`crops/coconut.md`)**: Separates allogamous cross-pollinated **Tall** cultivars (longevity, copra, wind tolerance) from autogamous self-pollinated **Dwarf** varieties (precocious 3–4 yr fruiting, accessible crown height) and **D × T / T × D hybrids**. Documents maritime salt-spray tolerance on well-drained sandy/atoll soils without waterlogging, `7.5 × 7.5 m` to `9.0 × 9.0 m` layouts, adult **500:320:1200 g NPK + MgO + 160 g borax** nutrition paired with ICAR-CPCRI critical boron levels (`0.87 mg/kg` soil, `13.27 mg/kg` foliar), Lethal Yellowing (`'Candidatus' Phytoplasma palmae`, *Haplaxius crudus*) field-resistance caveats (`Malayan Dwarf` and `Maypan` heavy mortality in Jamaica per Broschat et al. 2002 in Gurr et al. 2016) plus non-curative OTC suppression limits (McCoy 1973), dual-window **6–7 month tender water** vs **11–12 month copra** harvest, and overhead falling-nut crush hazard.
- **Establishment (`procedures/establish-coconut.md`)**: Translates cultivar selection, quarantine provenance outside LY zones, root-zone drainage engineering, residential drop-zone setbacks, `7.5–9.0 m` pit spacing, and ramped boron-calibrated basin fertilization into step-by-step establishment steps.
- **Harvest, Storage & Diagnostics (`procedures/harvest-coconut.md`)**: Details `25-day` tender water (`6–7 mo`; `7–8 mo` West Coast Tall) vs `35–40 day` mature copra (`11–12 mo`) harvest cycles, intact green husk and calyx retention delivering `~5 d` ambient / `>8–11 d` refrigerated (`13 ± 2 °C`) tender shelf life versus rapid spoilage of dehusked nuts, side-by-side diagnostics separating LY from asymmetric Fusarium wilt, K/Mg/Mn/B deficiencies, and *Oryctes rhinoceros* log sanitation, plus public overhead nut-pruning safety.

## 10-Dimension Task-Completion Review

| Crop | Ratings (`I/S/F/C/Q/T/D/G/O/N`) | Research `/40` | Usefulness `/40` | Structure `/20` | Total `/100` | Notes / Primary Gaps |
| --- | --- | --- | --- | --- | --- | --- |
| `coconut` | `4/4/4/4/4/4/4/3/4/4` | 40.0 | 38.75 | 20.0 | 98.75 | Preserves cross- vs self-pollination, LY resistance breakdown and OTC limits, CPCRI boron thresholds, dual 6–7 vs 11–12 mo harvests, intact-calyx `13 °C` storage, and falling-nut safety; industrial copra kiln moisture curves and non-Caribbean African/Pacific phytoplasma clade screening (`G=3`) remain lighter. |

## Validation & Remaining Gaps

- Every cited URL was fetched directly via `fetch_source.py` with HTTP 200 status and primary text inspection prior to authoring.
- Remaining enrichment actions: incorporate peer-reviewed copra kiln drying temperature/moisture stability curves (<6% moisture) and localized East/West African Lethal Decline resistance screening trials (`G=4`).
