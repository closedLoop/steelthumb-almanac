---
type: Procedure
title: 'Harvest and handle buckwheat microgreens: cut above hulls before true-leaf bitterness'
status: draft
sources:
- id: cornell-buckwheat
  title: 'Fagopyrum esculentum (Buckwheat): Photosensitization and Allergy Profile (Cornell Poisonous Plants)'
  resource: https://poisonousplants.ansci.cornell.edu/buckwheat.html
- id: psu-food-safety
  title: Ensuring Food Safety in Microgreens Production (Penn State Extension)
  resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
- id: unh-fsma
  title: 'Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA? (UNH Extension)'
  resource: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
- id: fda-produce-safety
  title: FSMA Final Rule on Produce Safety (US FDA)
  resource: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
- id: johnny-buckwheat-2151
  title: 'Buckwheat Organic Shoot Seed (Johnny''s Selected Seeds 2151SG)'
  resource: https://www.johnnyseeds.com/vegetables/shoots/buckwheat-organic-shoot-seed-2151SG.html
- id: johnny-shoots-8222
  title: 'Shoots Growing Instructions: Sunflower, Pea, Buckwheat (Johnny''s Selected Seeds 8222)'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf
- id: kalinova-2023
  title: 'Comparison of bitterness and phenolics across unsoaked Jana buckwheat sprouts and microgreens (Pexova Kalinova & Mayowa Nojeem, 2023)'
  resource: https://ojs.sazu.si/fagopyrum/article/download/8045/7523
- id: pmc-9689458
  title: 'Postharvest storage temperatures and sanitization shelf life in buckwheat microgreens (PMC9689458, 2022)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9689458
- id: kreft-2013
  title: 'Fagopyrin localization in cotyledons and recommended daily raw intake cap (Kreft, Janes & Kreft, 2013)'
  resource: https://reference-global.com/article/10.2478/acph-2013-0031
- id: pmc-4869006
  title: 'Buckwheat sprouts and microgreens: nutritional profile, heavy-metal uptake, and fagopyrin safety (Sytar et al., 2016)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4869006
- id: pmc-13606827
  title: 'Fagopyrin F quantification, thermal reduction, and fagopyrism evidence review (PMC13606827, 2026)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13606827
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/buckwheat-microgreens.md
  claims:
  - id: harvest-buckwheat-cotyledon-before-bitterness
    kind: recommendation
    statement: Harvest crisp buckwheat shoots at 7 to 12 days (roughly 3 to 6 inches tall, or 10 mm above mats in Jana trials) as bright green cotyledons open fully, before emerging true leaves impart harsh bitterness and woody stem fiber.
    applicability:
      conditions: Fresh eating quality harvest prior to true-leaf phenolic/tannin astringency.
    quantity:
      property: shoot_harvest_days
      unit: d
      min: 7
      max: 12
    evidence:
    - source_id: johnny-buckwheat-2151
      relation: supports
      locator: Harvest at 7 to 12 days, 3 to 4 inches tall
    - source_id: johnny-shoots-8222
      relation: qualifies
      locator: Shoot tech sheet 3 to 6 inch cutting window before fiber toughening
    - source_id: kalinova-2023
      relation: supports
      locator: Jana cut 10 mm above mat at 11 DAS; notes unpleasant bitterness when left too long into true-leaf stage
  - id: harvest-buckwheat-cut-above-hulls
    kind: recommendation
    statement: Shear stems strictly ABOVE any fallen or low-clinging triangular achenes with sanitized sharp blades, pluck or discard stubborn hull-bound shoots, never include hard pericarps in fresh packs, and observe Produce Safety Rule clean-cut boundaries rather than whole-sprout rules.
    applicability:
      conditions: Physical pericarp exclusion and food-safety harvest hygiene.
    quantity:
      property: minimum_mat_cut_clearance
      unit: mm
      value: 10
    evidence:
    - source_id: johnny-shoots-8222
      relation: supports
      locator: Cut cleanly above remaining hulls and pick clear or discard clung hulls
    - source_id: kalinova-2023
      relation: supports
      locator: 10 mm cutting height above germination mat
    - source_id: psu-food-safety
      relation: supports
      locator: Sanitized harvest tools and excluding hull/substrate microbial reservoirs
    - source_id: unh-fsma
      relation: supports
      locator: Substrate-cut microgreens distinct from whole-sprout Subpart M coverage
    - source_id: fda-produce-safety
      relation: supports
      locator: US FDA Produce Safety Rule raw produce standard
  - id: harvest-buckwheat-chill-5c-and-intake-warning
    kind: recommendation
    statement: Refrigerate cut buckwheat shoots promptly to 5 °C because shoots collapse within 1 to 2 days at 25 °C (lasting up to 8 to 12 days cooled in vented packaging after gentle sanitation), and advise moderating heavy raw intake or unheated juicing below ~40 g fresh/day due to light-activated cotyledon fagopyrin photosensitivity.
    applicability:
      conditions: Postharvest cold storage and raw dietary safety advisory for green Fagopyrum cotyledons.
    quantity:
      property: recommended_chill_temp_c
      unit: °C
      value: 5
    evidence:
    - source_id: pmc-9689458
      relation: supports
      locator: 5 °C optimal storage (8-12 d LDPE cooled vs 1-2 d ambient collapse at 25 °C)
    - source_id: kreft-2013
      relation: supports
      locator: <40 g/day fresh cotyledon limit against hypericin-like fagopyrism
    - source_id: pmc-4869006
      relation: supports
      locator: Reaffirms <40 g/day fresh shoot/cotyledon cap
    - source_id: pmc-13606827
      relation: qualifies
      locator: Human fagopyrism reports scarce; thermal preparation drops fagopyrin F unlike raw shoots/juice
    - source_id: cornell-buckwheat
      relation: supports
      locator: Buckwheat primary photosensitization (fagopyrism) and allergen awareness
---
Harvesting [buckwheat microgreens](../crops/buckwheat-microgreens.md) balances sweet-tart tenderness against seed-hull exclusion, ultra-rapid ambient wilt, and light-formed cotyledon fagopyrin moderation per the [microgreen water and handling guide](../guides/microgreen-water-and-handling.md).[^johnny-shoots-8222][^pmc-9689458][^kreft-2013]

<a id="harvest-buckwheat-cotyledon-before-bitterness"></a>
1. **Cut at bright cotyledon expansion before true-leaf bitterness**: Time harvest between 7 and 12 days after sowing when shoots reach 3 to 4 inches (or up to 6 inches for extra tray mass) with expanded flat tart cotyledons just prior to true-leaf unfolding.[^johnny-buckwheat-2151][^johnny-shoots-8222] Allowing true leaves to overtake the canopy sharpens bitter astringency and toughens stems (`kalinova-2023` reports unpleasant bitterness climbing sharply in late microgreen harvests compared with tender younger shoots).[^kalinova-2023]

<a id="harvest-buckwheat-cut-above-hulls"></a>
2. **Pre-dry canopy, cut ABOVE all seed hulls, and enforce clean-cut hygiene**: Hold back watering ahead of cutting so shoots stand crisp. Using sanitized stainless shears or a clean harvest knife, slice horizontally at least 10 mm above the mat—and always ABOVE settled triangular hulls resting on the bed—discarding any stubborn shoots whose cotyledons remain locked inside un-shed brown achenes.[^kalinova-2023][^johnny-shoots-8222][^psu-food-safety] Cutting cleanly above hulls and substrate eliminates choking hazards and excludes soak-borne pericarp microbes while keeping harvested greens under standard Produce Safety Rule handling rather than sprouted-seed regulations.[^unh-fsma][^fda-produce-safety][^psu-food-safety]

<a id="harvest-buckwheat-chill-5c-and-intake-warning"></a>
3. **Chill immediately to 5 °C and communicate the raw intake cap**: Unrefrigerated buckwheat microgreens deteriorate within 1 to 2 days at `25 °C`; pack gently in vented cold-chain containers and hold near `5 °C` (`8–12 d` storage achieved in chilled ventilated LDPE bags with clean handling).[^pmc-9689458] For raw salads and especially unheated green juices, include a clear label or user advisory limiting daily intake of light-exposed green cotyledons below roughly `40 g fresh weight/day` to avoid theoretical primary skin photosensitivity (**fagopyrism**) documented in animal feeding and hypericin pharmacology—noting that cooking sharply reduces fagopyrin F whereas raw juice concentrates cotyledon pigments—and disclose rare buckwheat allergy risk.[^kreft-2013][^pmc-4869006][^pmc-13606827][^cornell-buckwheat]

[^cornell-buckwheat]: Cornell University Poisonous Plants, *Fagopyrum esculentum (Buckwheat)*: https://poisonousplants.ansci.cornell.edu/buckwheat.html
[^psu-food-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production*: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^unh-fsma]: UNH Extension, *Sprouts or Microgreens: Where Does Your Farm Fall Under FSMA?*: https://extension.unh.edu/blog/2021/10/sprouts-or-microgreens-where-does-your-farm-fall-under-fsma
[^fda-produce-safety]: US FDA, *FSMA Final Rule on Produce Safety*: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
[^johnny-buckwheat-2151]: Johnny's Selected Seeds, *Buckwheat Organic Shoot Seed (2151SG)*: https://www.johnnyseeds.com/vegetables/shoots/buckwheat-organic-shoot-seed-2151SG.html
[^johnny-shoots-8222]: Johnny's Selected Seeds, *Shoots Growing Instructions (8222)*: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf
[^kalinova-2023]: Pexová Kalinová & Mayowa Nojeem (2023), *Fagopyrum* ('Jana' buckwheat microgreens & bitterness): https://ojs.sazu.si/fagopyrum/article/download/8045/7523
[^pmc-9689458]: Postharvest storage temperatures and sanitization shelf life in buckwheat microgreens (2022, PMC9689458): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9689458
[^kreft-2013]: Kreft, Janeš & Kreft (2013), *Acta Pharmaceutica* (fagopyrin localization & <40 g/day limit): https://reference-global.com/article/10.2478/acph-2013-0031
[^pmc-4869006]: Sytar et al. (2016), *Molecules* (PMC4869006, buckwheat sprout nutrition & safety): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4869006
[^pmc-13606827]: Fagopyrin F quantification and fagopyrism evidence review (2026, PMC13606827): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13606827
