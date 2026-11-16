---
type: Procedure
title: 'Harvest, Screen, and Shade-Dry Linden Flowers and Bracts'
description: 'Early-bloom dry-morning harvest of intact Tilia flower-plus-bract cymes, pre-pick screening for systemic street-tree pesticides, traffic dust, and aphid honeydew/sooty mold, plus low-moisture shade drying and tisane safety dosing.'
status: draft
sources:
  - id: ema_tiliae_overview
    title: 'European Medicines Agency (HMPC) — Tiliae flos (Lime flower) Monograph Summary'
    resource: 'https://www.ema.europa.eu/en/medicines/herbal/tiliae-flos'
  - id: ema_tiliae_report
    title: 'European Medicines Agency — Assessment Report on Tilia cordata, T. platyphyllos, T. × vulgaris flos'
    resource: 'https://www.ema.europa.eu/en/documents/herbal-report/draft-assessment-report-tilia-cordata-miller-tilia-platyphyllos-scop-tilia-x-vulgaris-heyne-or-their-mixtures-flos-first-version_en.pdf'
  - id: ema_tiliae_addendum
    title: 'European Medicines Agency — Addendum to Assessment Report on Tiliae flos'
    resource: 'https://www.ema.europa.eu/en/documents/herbal-report/addendum-assessment-report-tilia-cordata-miller-tilia-platyphyllos-scop-tilia-x-vulgaris-heyne-flos_en.pdf'
  - id: pmc_11747248
    title: 'Yüksel et al. (2025) — Tilia cordata & T. platyphyllos flower-and-bract chemistry & drying (PMC11747248)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11747248/'
  - id: oda_bee_brochure
    title: 'Oregon Department of Agriculture — Protecting Pollinators & Linden (Tilia) Neonicotinoid Advisories'
    resource: 'https://www.oregon.gov/oda/Documents/Publications/PesticidesPARC/BeeBrochure.pdf'
  - id: wsu_linden_aphid
    title: 'WSU Hortsense — Linden (Tilia): Linden Aphid & Honeydew Management'
    resource: 'https://hortsense.cahnrs.wsu.edu/fact-sheet/lindentilia-linden-aphid/'
  - id: portland_tilia
    title: 'City of Portland Urban Forestry — Tilia Trees, Aphids, and Neonicotinoid Pesticide Advisory'
    resource: 'https://www.portland.gov/trees/news/2023/6/28/tilia-trees-portland-aphids-and-pesticide-advisory'
  - id: rhs_edible_flowers
    title: 'Royal Horticultural Society — Edible Flowers (pesticide-free boundary and traffic-dust exclusion)'
    resource: 'https://www.rhs.org.uk/herbs/edible-flowers'
  - id: cornell_tilia
    title: 'Cornell University eCommons — Tilia Species Urban Stress & Street-Tree Factsheet'
    resource: 'https://ecommons.cornell.edu/entities/publication/95396900-d0a0-487f-affd-4919f77d5402'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: preharvest-pesticide-dust-honeydew-gate
      kind: recommendation
      statement: 'Verify zero non-food systemic ornamental pesticide history (excluding all unverified street/park/parking-lot lindens due to neonicotinoid nectar translocation), reject traffic-dusted roadside canopies, and exclude branches glazed with aphid honeydew or black sooty mold.'
      quantity:
        property: clean_hold_period_minimum
        unit: days
        value: 90
      evidence:
        - source_id: oda_bee_brochure
          relation: supports
          locator: 'Translocation of systemic neonicotinoids into Tilia flowers/nectar'
        - source_id: portland_tilia
          relation: supports
          locator: 'Street-tree aphid treatment & neonicotinoid caution'
        - source_id: wsu_linden_aphid
          relation: supports
          locator: 'Leaf underside aphid honeydew glaze and secondary black sooty mold'
        - source_id: rhs_edible_flowers
          relation: supports
          locator: 'Zero home pesticides, 3-month hold, and traffic-dust avoidance'
        - source_id: cornell_tilia
          relation: qualifies
          locator: 'Tree urban-pollution tolerance does not make street crowns food-clean'
    - id: early-bloom-dry-morning-pick
      kind: recommendation
      statement: 'Harvest intact 2–7-flowered cymes together with their smooth linguiform bract on a dry clear morning just as most blossoms open cleanly, leaving bees undisturbed and keeping foreign matter below 2%.'
      quantity:
        property: foreign_matter_maximum
        unit: '%'
        value: 2
      evidence:
        - source_id: ema_tiliae_report
          relation: supports
          locator: 'Definition of intact inflorescence + attached bract (2–7 flowers) and <= 2% foreign matter ceiling'
        - source_id: pmc_11747248
          relation: supports
          locator: 'May–June harvest of T. cordata and T. platyphyllos flowers + attached bracts'
        - source_id: rhs_edible_flowers
          relation: supports
          locator: 'Dry morning pick timing for edible blossoms'
    - id: immediate-shade-low-moisture-dry
      kind: recommendation
      statement: 'Spread harvested flowers and bracts thinly at shaded room temperature with dry airflow immediately after picking — high ambient humidity rapidly degrades volatile oil (0.02–0.1%) and floral aroma.'
      quantity:
        property: infusion_portion_mass
        unit: g
        min: 1.5
        max: 4
      evidence:
        - source_id: ema_tiliae_report
          relation: supports
          locator: 'Prompt drying under low ambient moisture to protect volatile oil (0.02–0.1%) and flavor'
        - source_id: pmc_11747248
          relation: supports
          locator: 'Room-temperature shaded drying out of direct sunlight'
        - source_id: ema_tiliae_overview
          relation: supports
          locator: 'Herbal tea single dose 1.5–4 g and hypersensitivity caution'
        - source_id: ema_tiliae_addendum
          relation: qualifies
          locator: 'Safety review and hypersensitivity status update'
  relations:
    - predicate: applies_to
      target: /crops/linden-flower.md
---

# Procedure: Harvest, Screen, and Shade-Dry Linden Flowers and Bracts

This procedure directs clean picking, contamination screening, low-moisture shade drying, and tisane portioning for [Linden Flower](../crops/linden-flower.md) (*Tilia cordata*, *T. platyphyllos*, and *T. × vulgaris*).

## Step 1: Run pre-harvest systemic pesticide, dust & honeydew checks

<a id="preharvest-pesticide-dust-honeydew-gate"></a>Before lifting baskets under any flowering linden, pass all four food-hygiene checks:

1. **Zero non-food systemic ornamental pesticide boundary:** Never forage municipal street trees, park trees, commercial plaza trees, or manicured apartment lindens unless documented multi-year tree-care logs guarantee zero soil drenches or trunk injections (especially imidacloprid, dinotefuran, thiamethoxam, clothianidin, acetamiprid, or acephate); these compounds move systemically through sap straight into *Tilia* blossoms and nectar.[^oda_bee_brochure][^portland_tilia] On private young nursery saplings, maintain at least a **`90-day`** spray-free hold before future-season harvest.[^rhs_edible_flowers]
2. **Species check:** Confirm smooth, nearly hairless yellowish-green bracts (*T. cordata* / *T. platyphyllos* / *T. × vulgaris*) and skip dense felted white-backed *T. tomentosa* bracts.[^ema_tiliae_report]
3. **Traffic-dust clearance:** Skip canopies overhanging roadways or busy dust corridors even though linden tolerates urban particulates.[^rhs_edible_flowers][^cornell_tilia]
4. **Aphid honeydew & sooty mold inspection:** Inspect leaf undersides for *Eucallipterus tiliae* colonies and touch bracts gently — skip any branch showing sticky glossy **honeydew** residue or black **sooty mold** crust, and avoid flowers under visible dead-bee falls.[^wsu_linden_aphid][^oda_bee_brochure]

## Step 2: Pick intact blossom-plus-bract clusters on a dry morning

<a id="early-bloom-dry-morning-pick"></a>Harvest during the brief May–July flush **on a dry, calm morning** right after surface dew dries, selecting fragrant cream-yellow cymes (`2–7`, up to `16` flowers) where fresh buds and newly opened petals predominate over fading brownish flowers or swelling seed nutlets.[^rhs_edible_flowers][^pmc_11747248][^ema_tiliae_report] Snip or pluck the peduncle cleanly with its **attached chartreuse linguiform bract** intact — herbal tisane tradition and Ph.Eur. monograph standards require both flowers and bract together.[^ema_tiliae_report][^pmc_11747248] Keep leaves, woody twigs, and insects out of baskets so total foreign matter remains **`<= 2%`**.[^ema_tiliae_report]

## Step 3: Spread immediately in shaded, low-humidity airflow & dose safely

<a id="immediate-shade-low-moisture-dry"></a>Never leave damp *Tilia* clusters compacted in buckets or warm car trunks: volatile oil (`0.02–0.1%`) and honey-sweet aroma spoil fast in stale moisture.[^ema_tiliae_report] Spread clean inflorescences in a **single uncrowded layer** on breathable screens at **shaded room temperature out of direct sunlight**, running gentle dry airflow until flowers and thin papery bracts turn briskly crisp.[^pmc_11747248][^ema_tiliae_report] Store dry airtight in dark glass.

To brew linden tisane, steep EMA monograph portions of **`1.5–4 g`** dried blossom-and-bract per cup of hot water, avoiding consumption by anyone with Asteraceae/botanical pollen-flower hypersensitivity (`ema_tiliae_overview`) and moderating routine heavy intake given minor piperidine alkaloids (`tiliine A`, `tiliamine B`, `tilacetine A`) identified in `PMC11747248`.[^ema_tiliae_overview][^ema_tiliae_addendum][^pmc_11747248]

---

## References

[^ema_tiliae_overview]: [European Medicines Agency (HMPC) — Tiliae flos (Lime flower) Monograph Summary](https://www.ema.europa.eu/en/medicines/herbal/tiliae-flos)
[^ema_tiliae_report]: [European Medicines Agency — Assessment Report on Tilia cordata, T. platyphyllos, T. × vulgaris flos](https://www.ema.europa.eu/en/documents/herbal-report/draft-assessment-report-tilia-cordata-miller-tilia-platyphyllos-scop-tilia-x-vulgaris-heyne-or-their-mixtures-flos-first-version_en.pdf)
[^ema_tiliae_addendum]: [European Medicines Agency — Addendum to Assessment Report on Tiliae flos](https://www.ema.europa.eu/en/documents/herbal-report/addendum-assessment-report-tilia-cordata-miller-tilia-platyphyllos-scop-tilia-x-vulgaris-heyne-flos_en.pdf)
[^pmc_11747248]: [Yüksel et al. (2025) — Tilia cordata & T. platyphyllos flower-and-bract chemistry & drying (PMC11747248)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11747248/)
[^oda_bee_brochure]: [Oregon Department of Agriculture — Protecting Pollinators & Linden (Tilia) Neonicotinoid Advisories](https://www.oregon.gov/oda/Documents/Publications/PesticidesPARC/BeeBrochure.pdf)
[^wsu_linden_aphid]: [WSU Hortsense — Linden (Tilia): Linden Aphid & Honeydew Management](https://hortsense.cahnrs.wsu.edu/fact-sheet/lindentilia-linden-aphid/)
[^portland_tilia]: [City of Portland Urban Forestry — Tilia Trees, Aphids, and Neonicotinoid Pesticide Advisory](https://www.portland.gov/trees/news/2023/6/28/tilia-trees-portland-aphids-and-pesticide-advisory)
[^rhs_edible_flowers]: [Royal Horticultural Society — Edible Flowers (pesticide-free boundary and traffic-dust exclusion)](https://www.rhs.org.uk/herbs/edible-flowers)
[^cornell_tilia]: [Cornell University eCommons — Tilia Species Urban Stress & Street-Tree Factsheet](https://ecommons.cornell.edu/entities/publication/95396900-d0a0-487f-affd-4919f77d5402)
