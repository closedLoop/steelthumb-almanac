# Crop Review — Wormwood (*Artemisia absinthium*)

- **Slug:** `wormwood`
- **Cluster:** `w2-c9-aperitif-botanicals` (Wave 2)
- **Group:** `herb-spice-flower`
- **Status:** `draft` (OKF v0.2 complete; awaiting cluster-wide audit)

## Authoring walk

Eleven verified sources were inspected across botanical, extension, peer-reviewed phytochemical/toxicology, and EU/US regulatory authorities (`USDA GRIN-Global`, `NC State Extension`, `Cornell Home Gardening`, `RHS`, `USDA-FS FEIS`, `PMC7570121`, `PMC8912113`, `EMA/HMPC/751490/2016 Corr. 1` Monograph, `EMA/HMPC/751484/2016` Assessment Report, `EMA/HMPC/732886/2010 Rev. 1` Thujone Statement, and `US 21 CFR 172.510`). Genuine cross-source differences—including regional plant size (`RHS` vs `NCSU`), mixed species-dependent allelopathy (`Hoffman & Hazlett 1977`), altitude chemotype shift (`>1,000 m alpha-thujone` vs `<1,000 m (Z)-epoxyocimene`), extraction divergence (`~35%` aqueous tea vs `62 mg/L` `95% EtOH`), and US vs. EU thujone food law—were preserved accurately alongside clear biliary/pregnancy contraindications.

### Bundle files authored
- Crop hub: [wormwood.md](file:///home/gibson/orca/steelthumb-almanac/skills/steelthumb-almanac/references/crops/wormwood.md)
- Establishment & pruning procedure: [establish-wormwood.md](file:///home/gibson/orca/steelthumb-almanac/skills/steelthumb-almanac/references/procedures/establish-wormwood.md)
- Harvest & ambient curing procedure: [harvest-wormwood.md](file:///home/gibson/orca/steelthumb-almanac/skills/steelthumb-almanac/references/procedures/harvest-wormwood.md)
- Source synthesis & gaps: [wormwood-research.md](file:///home/gibson/orca/steelthumb-almanac/skills/steelthumb-almanac/references/sources/wormwood-research.md)

## Ten-dimension rubric evaluation

| Code | Dimension | Weight | Score (0–4) | Weighted | Rationale |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **I** | Identity & Taxonomy | 10% | 4 | 10.00 | GRIN taxonomy, Asteraceae habit, silver trichomes, basal/upper leaf shift, and cypsela achene verified. |
| **S** | Site, Soil & Climate | 10% | 4 | 10.00 | Full sun, `pH 6.0–7.0`, lean dry gravelly loam, `Zones 3–9`, and wet-soil/humid climate stress detailed. |
| **F** | Fertility, Propagation & Planting | 15% | 4 | 15.00 | Light-pressed seed, softwood/semi-ripe cuttings, `3–4 yr` division, low-fertility guidance, and `0.6–1.5 m` regional spacing covered. |
| **C** | Cultivars & Varieties | 5% | 3 | 3.75 | Altitude/regional `alpha-thujone` vs `(Z)-epoxyocimene` chemotype differences documented; named distiller clones sparse in public extension sheets. |
| **Q** | Quantities & Units | 10% | 4 | 10.00 | `pH 6.0–7.0`, `0.6–1.5 m` spacing, `0.2–1.5%` oil, `<6.0 mg/day` thujone, `2–3 g/day` dried herb (`<=2 wks`), `35 mg/kg` EU cap, and `1,000 m` chemotype shift structured. |
| **T** | Harvest, Postharvest & Culinary/Use | 15% | 4 | 15.00 | June–July first-flower cut above woody base and critical ambient-temperature shaded room drying (`heat-avoidance`) documented. |
| **D** | Diagnostics, Pests & Diseases | 10% | 4 | 10.00 | Wet-soil root rot differentiation, over-fertility legginess, weed/deadheading control, and Hoffman & Hazlett selective allelopathy evidence covered. |
| **G** | Explicit Gaps & Conflicts | 5% | 4 | 5.00 | Preserves US thujone-free vs EU `35 mg/kg` law, EMA `3 mg` vs `<6.0 mg` update, water vs ethanol thujone transfer, and cultivar/yield gaps. |
| **O** | OKF v0.2 Conformance | 10% | 4 | 10.00 | Valid claim kinds, quoted scalars, `ontology_version: '0.2'`, `applies_to` link, matching anchors, valid quantities, and complete footnotes. |
| **N** | Non-trivial Safety & Lookalikes | 10% | 4 | 10.00 | Explains `GABA_A` thujone neurotoxicity, US `21 CFR 172.510` thujone-free law, contact dermatitis, and pregnancy/lactation/`<18`/biliary/liver exclusions. |

**Rubric rating:** `4/4/4/3/4/4/4/4/4/4` (`I=4, S=4, F=4, C=3, Q=4, T=4, D=4, G=4, O=4, N=4`) — **Total: 98.75 / 100**

## Remaining gaps for future iterations

1. **Named low-thujone cultivars (`C`):** Verify agronomic performance and sensory bitterness (`absinthin` retention) of bred low-thujone / thujone-free commercial selections versus wild chemotypes.
2. **Biomass yield curves by spacing (`F/T`):** Add commercial field-scale dried herb yields (`t/ha`) across 1st vs 2nd cutting cycles.

## Validation note

- Verified HTTP 200 status and inspected full text/PDF contents for all 11 cited URLs (`USDA GRIN-Global`, `NC State Extension`, `Cornell Home Gardening`, `RHS`, `USDA-FS FEIS`, `PMC7570121`, `PMC8912113`, `EMA/HMPC/751490/2016 Corr. 1`, `EMA/HMPC/751484/2016`, `EMA/HMPC/732886/2010 Rev. 1`, and `21 CFR 172.510`).
- `python3 /home/gibson/.gemini/antigravity-cli/brain/29768381-aaf2-4d33-92d4-e38c67af8047/scratch/audit_crop.py angelica juniper-berry wormwood yellow-gentian` — `PASS` (`4` crop collections, `16` cached concepts checked).
- `python3 .agents/skills/build-crop-knowledge/scripts/check_bundle.py skills/steelthumb-almanac/references` — `PASS` (`2343` documents, `7654` claims, `14534` local references; structural checks only).
