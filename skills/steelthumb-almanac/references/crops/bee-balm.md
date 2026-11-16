---
type: Crop
title: 'Bee Balm: Crop Profile'
description: 'Monarda didyma and M. fistulosa botanical identity distinct from Citrus bergamia, full-sun airflow and resistant cultivars for powdery mildew control, regular division, and leaf/petal tisane harvest.'
status: draft
sources:
  - id: itis-monarda-didyma
    title: 'ITIS Report: Monarda didyma L. (TSN 32283)'
    resource: https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=32283
  - id: itis-monarda-fistulosa
    title: 'ITIS Report: Monarda fistulosa L. (TSN 565311)'
    resource: https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=565311
  - id: itis-citrus-bergamia
    title: 'ITIS Report: Citrus aurantium ssp. bergamia / Citrus x aurantium (TSN 524859)'
    resource: https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=524859
  - id: ncsu-monarda-didyma
    title: 'NC State Extension Gardener Plant Toolbox: Monarda didyma'
    resource: https://plants.ces.ncsu.edu/plants/monarda-didyma/
  - id: ncsu-monarda-fistulosa
    title: 'NC State Extension Gardener Plant Toolbox: Monarda fistulosa'
    resource: https://plants.ces.ncsu.edu/plants/monarda-fistulosa/
  - id: cornell-bee-balm
    title: 'Cornell Home Gardening Growing Guide: Bee Balm (Monarda didyma)'
    resource: https://gardening.cornell.edu/homegardening/scene13fe.html
  - id: usda-modi
    title: 'USDA NRCS Plant Guide: Scarlet Beebalm, Monarda didyma'
    resource: https://plants.sc.egov.usda.gov:443/DocumentLibrary/plantguide/pdf/pg_modi.pdf
  - id: usda-mofi
    title: 'USDA NRCS Plant Guide: Wild Bergamot, Monarda fistulosa'
    resource: https://plants.sc.egov.usda.gov:443/DocumentLibrary/plantguide/pdf/pg_mofi.pdf
  - id: cbg-monarda
    title: 'Chicago Botanic Garden Plant Evaluation Notes Issue 12: A Comparative Study of Monarda'
    resource: https://www.chicagobotanic.org/downloads/planteval_notes/no12_monarda.pdf
  - id: uw-powdery-mildew
    title: 'UW-Madison Horticulture Extension / PDDC D0084: Powdery Mildew of Herbaceous Ornamentals'
    resource: https://hort.extension.wisc.edu/articles/powdery-mildew-herbaceous-ornamental/
  - id: purdue-ho28
    title: 'Purdue Extension HO-28-W: Growing Herbs'
    resource: https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html
  - id: rhs-edible-flowers
    title: 'RHS Gardening: Edible Flowers Harvesting and Safety'
    resource: https://www.rhs.org.uk/herbs/edible-flowers
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: botanical-identity-and-citrus-separation
      kind: descriptive
      statement: 'Garden bee balm encompasses rhizomatous North American Lamiaceae perennials Monarda didyma (scarlet beebalm, Oswego tea) and Monarda fistulosa (wild bergamot) plus their hybrids, completely unrelated botanically to Citrus bergamia / Citrus x aurantium (Rutaceae bergamot orange used in Earl Grey tea).'
      evidence:
        - source_id: itis-monarda-didyma
          relation: supports
          locator: TSN 32283 Lamiaceae classification and native origin
        - source_id: itis-monarda-fistulosa
          relation: supports
          locator: TSN 565311 wild bergamot classification
        - source_id: itis-citrus-bergamia
          relation: supports
          locator: TSN 524859 Rutaceae Citrus x aurantium taxonomy
        - source_id: usda-modi
          relation: supports
          locator: Oswego tea ethnobotany taught by the Oswego tribe
    - id: species-moisture-split
      kind: descriptive
      statement: 'Monarda didyma demands moist, humus-rich, well-drained soil (Zones 4-9) and quickly mildews when drought-stressed, whereas Monarda fistulosa (Zones 3a-9b) tolerates drier upland, rocky, and clay soils.'
      evidence:
        - source_id: ncsu-monarda-didyma
          relation: supports
          locator: Cultural Conditions (moist humus soil, Zones 4-9)
        - source_id: usda-modi
          relation: supports
          locator: Adaptation and NY/MI conservation status
        - source_id: ncsu-monarda-fistulosa
          relation: supports
          locator: Cultural Conditions (Zones 3a-9b, shallow rocky/clay drought tolerance)
        - source_id: usda-mofi
          relation: supports
          locator: Habitat and adaptation range
    - id: sun-spacing-airflow-mildew-control
      kind: recommendation
      statement: 'Plant bee balm 18-24 in (45-60 cm) apart in full sun (at least 6 hr daily) with consistent root moisture and drip rather than overhead watering to keep foliage dry and curb powdery mildew.'
      quantity:
        property: plant_spacing
        unit: in
        min: 18
        max: 24
      evidence:
        - source_id: usda-modi
          relation: supports
          locator: Establishment (18-24 in spacing for 24-36 in clumps)
        - source_id: cbg-monarda
          relation: supports
          locator: Trial conditions (8-10 hr full sun, air circulation)
        - source_id: uw-powdery-mildew
          relation: supports
          locator: Disease management (spacing, sun, moisture balance, drip irrigation)
        - source_id: ncsu-monarda-didyma
          relation: supports
          locator: Disease control and spacing notes
    - id: mildew-resistant-cultivars-cbg
      kind: recommendation
      statement: 'Select mildew-resistant clones identified in 4-year Chicago Botanic Garden trials such as Marshalls Delight (<=5% infection) or Raspberry Wine, Colrain Red, Rose Queen, Rosy-Purple, Violet Queen, and M. fistulosa f. albescens (<25% infection) rather than susceptible Cambridge Scarlet or Croftway Pink.'
      evidence:
        - source_id: cbg-monarda
          relation: supports
          locator: Four-year 41-taxon powdery mildew resistance ratings table and text
    - id: regular-clump-division-cycle
      kind: recommendation
      statement: 'Divide creeping clumps every 2-4 years (2-3 years per USDA and Cornell; 3-4 years per Chicago Botanic Garden) in spring or autumn, replanting vigorous outer shoots and discarding aging woody centers to preserve vigor and airflow.'
      quantity:
        property: division_interval
        unit: yr
        min: 2
        max: 4
      evidence:
        - source_id: usda-modi
          relation: supports
          locator: Maintenance (divide every 2-3 years)
        - source_id: cornell-bee-balm
          relation: supports
          locator: Care (divide every 2-3 years, discard center)
        - source_id: cbg-monarda
          relation: qualifies
          locator: Maintenance recommendation (divide every 3-4 years)
    - id: sanitation-vs-stem-bee-habitat
      kind: descriptive
      statement: 'Post-season stem care presents a management conflict: powdery mildew guides (CBG, USDA, UW PDDC) advise cutting and destroying infected stems after frost to reduce overwintering spores, whereas NC State Extension recommends leaving 12-24 in hollow stems standing over winter for native stem-nesting bees.'
      evidence:
        - source_id: cbg-monarda
          relation: supports
          locator: Cutting back after frost to eliminate infected debris
        - source_id: uw-powdery-mildew
          relation: supports
          locator: Removing and destroying diseased plant debris (no cool backyard composting)
        - source_id: ncsu-monarda-didyma
          relation: qualifies
          locator: Maintenance (leave 12-24 in dead stems for native bees)
    - id: tisane-leaf-and-petal-harvest
      kind: recommendation
      statement: 'Harvest only disease-free, pesticide-free young leaves and scarlet or lavender tubular petals on dry mornings just before or during early bloom for fresh salads and dried Oswego tea tisanes, discarding any mildew- or rust-spotted tissue.'
      evidence:
        - source_id: usda-modi
          relation: supports
          locator: Ethnobotany and fresh/dried leaf and petal Oswego tea use
        - source_id: usda-mofi
          relation: supports
          locator: Leaf and flower infusion uses
        - source_id: purdue-ho28
          relation: supports
          locator: Dry morning herb harvest, <=1/3 canopy cut, shade drying, no oil storage
        - source_id: rhs-edible-flowers
          relation: supports
          locator: Monarda didyma edible petals, zero non-food pesticides (>=3-month wait), insect rinse, pollen caution
---

# Bee Balm (*Monarda didyma* & *Monarda fistulosa*)

**Bee balm** refers to aromatic, square-stemmed North American perennials in the mint family (Lamiaceae), grown for scarlet or lavender summer flower whorls, vigorous pollinator value, and spicy-minty leaf and petal tisanes (**Oswego tea**).[^itis-monarda-didyma][^itis-monarda-fistulosa][^usda-modi]

## Botanical identity: bergamot herb vs. bergamot orange

<a id="botanical-identity-and-citrus-separation"></a>Do not confuse garden bee balm with **bergamot orange** (*Citrus aurantium* ssp. *bergamia*, accepted *Citrus × aurantium* L. in family **Rutaceae**), the Mediterranean citrus peel source used to flavor commercial Earl Grey black tea.[^itis-citrus-bergamia] Bee balm earned the folk names "bergamot" and "wild bergamot" purely because its crushed Lamiaceae leaves carry a warm oregano-mint-citrus fragrance that resembles bergamot peel; Indigenous Oswego nations taught early American colonists to brew dried leaves and petals as **Oswego tea**.[^usda-modi][^usda-mofi]

<a id="species-moisture-split"></a>Garden plants fall into two parent species and their cultivated hybrids:
- **Scarlet bee balm (*Monarda didyma* L., TSN `32283`)**: Bright scarlet-red tubular blooms with red leafy bracts (`2–4 ft`, occasionally `5 ft` tall), rated USDA Zones `4–9`; naturally restricted to moist stream banks and rich woods (exploitably vulnerable in New York and extirpated in Michigan) and quick to mildew if soil dries out.[^itis-monarda-didyma][^ncsu-monarda-didyma][^usda-modi]
- **Wild bergamot (*Monarda fistulosa* L., TSN `565311`)**: Soft lavender to pinkish-white blooms (`2–4 ft` tall × `2–3 ft` wide), rated colder into Zones `3a–9b`; handles drier prairies, rocky limestone soils, and heavier clay far better than *M. didyma*, though prolonged drought still increases foliar disease.[^itis-monarda-fistulosa][^ncsu-monarda-fistulosa][^usda-mofi]
- **Garden hybrids (*M. didyma × M. fistulosa*)**: Combine vibrant pinks, violets, and reds with noticeably broader soil and mildew tolerance.[^cbg-monarda]

## Quick reference

| Topic | Operational Summary |
| --- | --- |
| **Material** | *Monarda didyma* (moist rich soil), *M. fistulosa* (drier prairie tolerance), or mildew-resistant hybrids (`'Marshalls Delight'`, `'Raspberry Wine'`, `'Colrain Red'`, `'Violet Queen'`).[^cbg-monarda][^ncsu-monarda-fistulosa] |
| **Site, Soil & pH** | Full sun (`>=6 hr`, ideally `8–10 hr`) for breezy drying; moist, organic, well-drained soil. Tolerates acid `<6.0` to neutral `6.0–7.4` (Cornell/USDA `6.0–7.0`; CBG thrived at `7.4` with leaf compost).[^cbg-monarda][^usda-modi][^ncsu-monarda-didyma] |
| **Planting & Spacing** | Space **`18–24 in` (`45–60 cm`)** apart (`24–36 in` mature clump width); cold-moist stratify seed `3 mo` at `<40 °F` (`1–4 °C`) or root `3–4 in` cuttings; propagate named clones by division.[^usda-modi][^usda-mofi][^cornell-bee-balm] |
| **Care & Division** | Thin tight spring stems or pinch at ~`1 ft` for airflow; mulch and water at soil level during dry spells; **divide clumps every `2–4 years`** before centers become woody.[^cornell-bee-balm][^cbg-monarda][^usda-modi] |
| **Diagnostics** | Dusty white/gray powder on leaves -> **powdery mildew** (overcrowded clumps, shade, drought stress, or susceptible cultivar; improve airflow and irrigation). Orange-brown spore pustules -> **rust**. Wilting hollowed stems -> **stalk borer** (split stem/prune below entry).[^uw-powdery-mildew][^cornell-bee-balm][^ncsu-monarda-didyma] |
| **Harvest & Prep** | Pick **unblemished, mildew-free, pesticide-free** young leaves and tubular petals on dry mornings before/early in bloom; shade-dry thoroughly; do not bottle fresh leaves in room-temperature oil.[^purdue-ho28][^rhs-edible-flowers][^usda-modi] |
| **Safety & Lookalikes** | Botanically distinct from Rutaceae *Citrus × aurantium* bergamot; observe `>=3-month` clean pesticide wait on bought ornamentals, exclude mildew/rust leaves, and note petal pollen allergies.[^itis-citrus-bergamia][^rhs-edible-flowers] |
| **Related Guides** | [Establish bee balm](../procedures/establish-bee-balm.md) · [Maintain & prevent mildew](../procedures/maintain-bee-balm.md) · [Harvest leaves & petals](../procedures/harvest-bee-balm.md) · [Source notes](../sources/bee-balm-research.md) |

## Powdery mildew prevention, division, and sanitation tradeoffs

<a id="sun-spacing-airflow-mildew-control"></a>Powdery mildew (*Podosphaera* / *Golovinomyces* spp. group on ornamentals) is the defining management problem of *Monarda*. Unlike wet-leaf blights, powdery mildew thrives when sheltered, humid microclimates sit over drought-stressed roots.[^uw-powdery-mildew] Prevent outbreaks structurally: site beds in **full sun (`>=6 hr`)**, space crowns **`18–24 in` (`45–60 cm`)** apart so wind clears stagnant humidity between stems, maintain consistent root moisture with organic mulch rather than drought-and-flood swings, and deliver water by drip or at the crown instead of overhead sprinklers.[^usda-modi][^cbg-monarda][^uw-powdery-mildew][^ncsu-monarda-didyma]

<a id="mildew-resistant-cultivars-cbg"></a>Genetics provides the largest single reduction in leaf drop. In a 4-year Chicago Botanic Garden trial of `41` *Monarda* selections in full sun without fungicides, **`'Marshalls Delight'`** kept foliar mildew at `<=5%`, and **`'Raspberry Wine'`**, **`'Colrain Red'`**, **`'Rose Queen'`**, **`'Rosy-Purple'`**, **`'Violet Queen'`**, and *M. fistulosa f. albescens* stayed under `25%` infection, whereas older classics `'Cambridge Scarlet'`, `'Croftway Pink'`, and `'Beauty of Cobham'` suffered severe leaf loss.[^cbg-monarda]

<a id="regular-clump-division-cycle"></a>Because creeping stolons rapidly pack beds with thin, shaded shoots, **divide clumps every `2–3 years`** (`usda-modi`, `cornell-bee-balm`)—or at latest every `3–4 years` (`cbg-monarda`)—discarding the exhausted, dead central ring and replanting only vigorous outer divisions.[^usda-modi][^cornell-bee-balm][^cbg-monarda] Also preserve a soil-fertility difference: USDA *pg_modi.pdf* notes an optional spring `10-10-10` topdress, whereas Chicago Botanic Garden maintained vigorous flowering and lower mildew pressure for `4` years using only pre-plant leaf compost and zero synthetic fertilizer.[^usda-modi][^cbg-monarda]

<a id="sanitation-vs-stem-bee-habitat"></a>Late-autumn stem handling presents a genuine horticultural vs. ecological tradeoff: Chicago Botanic Garden, USDA NRCS, and UW PDDC D0084 recommend cutting mildew-affected stems flush after frost and **removing/destroying infected trash** (never cold-composting spores back onto beds), whereas NC State Extension recommends leaving **`12–24 in` dead hollow stems** over winter to shelter native stem-nesting bees.[^cbg-monarda][^usda-modi][^uw-powdery-mildew][^ncsu-monarda-didyma] Choose flush removal and hot disposal when mildew was severe, and retain `12–24 in` stubble only on clean, disease-resistant *M. fistulosa* or resistant hybrid plantings.

## Tisane harvest and edible flower safety

<a id="tisane-leaf-and-petal-harvest"></a>Both young leaves and brightly colored tubular corolla petals infuse cleanly into warm or iced **Oswego tea** and brighten fresh herb salads.[^usda-modi][^usda-mofi][^rhs-edible-flowers] Gather on dry sunny mornings once dew clears, taking only spotless foliage free of white mildew hyphae or rust pustules, and pluck only from untreated organic stands (`>=3` months free of non-food ornamental pesticides per RHS).[^rhs-edible-flowers][^purdue-ho28][^cornell-bee-balm] Shade-dry stems until crisp, strip into dark airtight jars, and never submerge fresh *Monarda* leaves in room-temperature oil due to *Clostridium botulinum* risk.[^purdue-ho28]

## Sources and references

[^itis-monarda-didyma]: ITIS Report: *Monarda didyma* L. (TSN 32283) — <https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=32283>
[^itis-monarda-fistulosa]: ITIS Report: *Monarda fistulosa* L. (TSN 565311) — <https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=565311>
[^itis-citrus-bergamia]: ITIS Report: *Citrus aurantium* ssp. *bergamia* / *Citrus × aurantium* (TSN 524859) — <https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=524859>
[^ncsu-monarda-didyma]: NC State Extension Gardener Plant Toolbox: *Monarda didyma* — <https://plants.ces.ncsu.edu/plants/monarda-didyma/>
[^ncsu-monarda-fistulosa]: NC State Extension Gardener Plant Toolbox: *Monarda fistulosa* — <https://plants.ces.ncsu.edu/plants/monarda-fistulosa/>
[^cornell-bee-balm]: Cornell Home Gardening Growing Guide: Bee Balm (*Monarda didyma*) — <https://gardening.cornell.edu/homegardening/scene13fe.html>
[^usda-modi]: USDA NRCS Plant Guide: Scarlet Beebalm (*Monarda didyma*) — <https://plants.sc.egov.usda.gov:443/DocumentLibrary/plantguide/pdf/pg_modi.pdf>
[^usda-mofi]: USDA NRCS Plant Guide: Wild Bergamot (*Monarda fistulosa*) — <https://plants.sc.egov.usda.gov:443/DocumentLibrary/plantguide/pdf/pg_mofi.pdf>
[^cbg-monarda]: Chicago Botanic Garden Plant Evaluation Notes Issue 12: A Comparative Study of *Monarda* — <https://www.chicagobotanic.org/downloads/planteval_notes/no12_monarda.pdf>
[^uw-powdery-mildew]: UW-Madison Horticulture Extension / PDDC D0084: Powdery Mildew of Herbaceous Ornamentals — <https://hort.extension.wisc.edu/articles/powdery-mildew-herbaceous-ornamental/>
[^purdue-ho28]: Purdue Extension HO-28-W: Growing Herbs — <https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html>
[^rhs-edible-flowers]: RHS Gardening: Edible Flowers Harvesting and Safety — <https://www.rhs.org.uk/herbs/edible-flowers>
