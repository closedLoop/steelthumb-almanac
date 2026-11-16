---
type: Crop
title: 'Kapoor / Temperate Tulsi (Ocimum × africanum)'
description: Fast-maturing annual temperate basil chemotype with sweet tutti-frutti foliage and practical downy mildew resistance, botanically distinct from sacred O. tenuiflorum and woody O. gratissimum.
status: draft
sources:
  - id: grin_africanum
    title: 'USDA ARS GRIN-Global — Ocimum ×africanum Lour. Taxon Detail'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=463843'
  - id: johnny_6021
    title: "Johnny's Selected Seeds — Kapoor Tulsi Holy Basil Seed (6021)"
    resource: 'https://www.johnnyseeds.com/herbs/basil/holy-basil/kapoor-tulsi-holy-basil-basil-seed-6021.html'
  - id: strictly_temperate
    title: 'Strictly Medicinal Seeds — Tulsi, Temperate Holy Basil (O. africanum)'
    resource: 'https://strictlymedicinalseeds.com/product/tulsi-temperate-holy-basil-africanum-packet-of-50-seeds-organic/'
  - id: strictly_blog
    title: 'Strictly Medicinal Seeds — Tulsi / Holy Basil Type Comparisons'
    resource: 'https://blog.strictlymedicinalseeds.com/tulsi-holy-basil-type-comparisons/'
  - id: nparks_africanum
    title: 'NParks Flora & Fauna Web — Ocimum × africanum'
    resource: 'https://www.nparks.gov.sg/florafaunaweb/flora/5/7/5782'
  - id: ut_dm_2018
    title: 'UT West Tennessee AgResearch — 2018 Basil Downy Mildew Trials'
    resource: 'https://westtn.tennessee.edu/wp-content/uploads/sites/35/2021/09/BasilTrialsResults11-30-18.pdf'
  - id: uw_pddc
    title: 'UW-Madison Plant Disease Diagnostics Clinic — Basil Downy Mildew (D0015)'
    resource: 'https://hort.extension.wisc.edu/articles/basil-downy-mildew/'
  - id: uconn_dm
    title: 'UConn IPM — Downy Mildew of Basil'
    resource: 'https://ipm.cahnr.uconn.edu/downy-mildew-of-basil/'
  - id: umn_dm
    title: 'University of Minnesota Extension — Basil Downy Mildew'
    resource: 'https://extension.umn.edu/agriculture/specialty-crops/vegetable-farming/disease-management/basil-downy-mildew'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_group: herb-spice-flower
  claims:
    - id: kapoor-taxon-hybrid
      kind: descriptive
      statement: 'North American Kapoor or Temperate tulsi seed lines represent Ocimum × africanum Lour. (O. americanum × O. basilicum hybrid origin, syn. O. × citriodorum), growing as a compact 30–60 cm (12–24 in) bushy warm-season annual rather than sacred O. tenuiflorum.'
      quantity:
        property: mature_plant_height
        unit: cm
        min: 30
        max: 60
      evidence:
        - source_id: grin_africanum
          relation: supports
        - source_id: strictly_temperate
          relation: supports
        - source_id: nparks_africanum
          relation: supports
        - source_id: johnny_6021
          relation: qualifies
    - id: kapoor-chemotype-aroma
      kind: descriptive
      statement: 'Temperate tulsi foliage yields a mild sweet bubble-gum / tutti-frutti / spiced-coffee aroma high in rosmarinic acid (~5.53 mg/g dry weight) and floral monoterpenes (linalool, nerol, geraniol, citral) with low eugenol (~0.74 mg/g dry weight).'
      quantity:
        property: dry_leaf_rosmarinic_acid
        unit: mg/g
        value: 5.53
      evidence:
        - source_id: strictly_blog
          relation: supports
        - source_id: strictly_temperate
          relation: supports
        - source_id: johnny_6021
          relation: supports
    - id: kapoor-downy-mildew-resistance
      kind: descriptive
      statement: 'Field evaluations in humid trials rate Kapoor / Temperate O. × africanum types resistant or much less susceptible to Peronospora belbahrii downy mildew than sweet basil, while retaining vulnerability if extended leaf wetness persists.'
      evidence:
        - source_id: ut_dm_2018
          relation: supports
        - source_id: uw_pddc
          relation: supports
        - source_id: uconn_dm
          relation: qualifies
        - source_id: umn_dm
          relation: qualifies
        - source_id: johnny_6021
          relation: supports
    - id: kapoor-seed-saving-isolation
      kind: recommendation
      statement: 'Save open-pollinated seed from at least 12 isolated O. × africanum plants over a full ~120-day warm season, as flowers readily cross-pollinate via bees with other O. americanum / lemon basil selections.'
      quantity:
        property: days_to_seed_maturity
        unit: d
        value: 120
      evidence:
        - source_id: strictly_temperate
          relation: supports
---

**Kapoor / Temperate tulsi** (*Ocimum × africanum* Lour.) is a compact, fast-flowering annual tea basil suited to shorter temperate summers where tropical *Ocimum* species struggle to mature before frost.

## Botanical Identity and Trade Naming

<a id="kapoor-taxon-hybrid"></a>
USDA GRIN classifies *Ocimum × africanum* Lour. (syn. *O. × citriodorum* Vis., *O. americanum* var. *pilosum*) as the hybrid complex between *O. americanum* and *O. basilicum*[^grin_africanum]. Genetic verification of North American "Temperate Tulsi" and "Kapoor Tulsi" packets places them cleanly in *O. × africanum*, forming bushy globes roughly `30–60 cm` (`12–24 in`) tall with magenta-purple flowers, distinct from sacred *Ocimum tenuiflorum* (Rama and Krishna tulsi) profiled in [Holy basil](../crops/holy-basil.md) and taller woody clove-scented [Vana tulsi](../crops/vana-tulsi.md) (*Ocimum gratissimum*)[^strictly_temperate][^nparks_africanum][^johnny_6021]. Keep this naming boundary visible: commercial catalogs warn that listing Kapoor tulsi under *O. sanctum* is botanically incorrect[^johnny_6021], while Richo Cech notes "Kapoor" is a misnomer historically applied in Western herbal trade to distinguish fast-annual Temperate *O. × africanum* from Indian purple *O. tenuiflorum* types[^strictly_blog].

<a id="kapoor-chemotype-aroma"></a>
Chemical and sensory profiling separates Temperate tulsi cleanly from clove-rich basils: dried foliage assays ~`5.53 mg/g` rosmarinic acid and only ~`0.74 mg/g` eugenol alongside linalool, nerol, geraniol, and citral floral alcohols, giving leaves a characteristic sweet, tutti-frutti / bubble-gum / spiced-coffee aroma rather than hot pepper-clove bite[^strictly_blog][^strictly_temperate][^johnny_6021].

## Quick Reference

| Topic | Operational Summary | Authoritative Claim / Guide |
| --- | --- | --- |
| **Material** | True-to-type open-pollinated *O. × africanum* seed; keep distinct from Rama/Krishna *O. tenuiflorum* and Vana *O. gratissimum*. | [`#kapoor-taxon-hybrid`](#kapoor-taxon-hybrid) |
| **Site, Soil & pH** | Full sun (`6–8 hr` daily) in fertile, moist, well-drained soil after frost risk ends; optimal pH not specifically isolated from *O. basilicum* (typically mild acid–neutral). | [Establish Kapoor Tulsi](../procedures/establish-kapoor-temperate-tulsi.md) |
| **Planting & Spacing** | Surface-sow pressed onto moist media (`2–10 d` warm emergence); transplant/thin `20–45 cm` (`8–18 in`) apart after frost. | [Establish Kapoor Tulsi](../procedures/establish-kapoor-temperate-tulsi.md) |
| **Care & Pinching** | Drip/morning root-zone watering; pinch tips above an axillary leaf node pair at `15–20 cm` (`6–8 in`) to fork stems and slow bolting. | [Establish Kapoor Tulsi](../procedures/establish-kapoor-temperate-tulsi.md) |
| **Diagnostics / Investigate** | Check lower leaves for interveinal/vein-bounded yellowing mimicking N deficiency plus fuzzy gray-purple underside *P. belbahrii* spores in damp weather; inspect premature purple spikes reducing tender leaf yield. | [`#kapoor-downy-mildew-resistance`](#kapoor-downy-mildew-resistance) |
| **Harvest & Postharvest** | Begin stem-tip cuts at `40–60 d`; continuously debud emerging purple racemes for leaf yield; salvage asymptomatic leaves and trash infected plants if downy mildew strikes. | [Harvest Kapoor Tulsi](../procedures/harvest-kapoor-temperate-tulsi.md) |
| **Safety & Lookalikes** | Non-toxic culinary/tea herb; isolate outcrossing flowering plants (`>= 12` plants, `~120 d` to winnowed seed) from other *O. americanum*/*citriodorum* basils to avoid hybrid drift. | [`#kapoor-seed-saving-isolation`](#kapoor-seed-saving-isolation) |
| **Sources & Gaps** | 11 fetched sources across catalogs, USDA GRIN, NParks, and UT/UW/UConn/UMN/Rutgers extensions; gaps documented in source dossier. | [Research Dossier](../sources/kapoor-temperate-tulsi-research.md) |

## Disease Diagnostics and Seed Saving

<a id="kapoor-downy-mildew-resistance"></a>
In Tennessee's 53-cultivar 2018 field screening, `Kapoor Sacred` and `Lemon` earned `resistant` ratings to basil downy mildew (*Peronospora belbahrii*) while standard Genovese and sweet basils were rated `unacceptable`[^ut_dm_2018]. Extension plant pathology clinics emphasize that while hoary/lemon-basil ancestry (*O. americanum* × *O. basilicum*) confers substantially higher tolerance than *O. basilicum*[^uw_pddc][^uconn_dm][^umn_dm], gardeners should still scout lower leaves for vein-bounded or interveinal yellowing (frequently misdiagnosed as nitrogen deficiency) backed by fuzzy gray-purple sporangia on the abaxial surface during humid nights >=59°F (15°C)[^uw_pddc][^umn_dm]. Homeowner fungicides are ineffective; strip asymptomatic tops immediately for fresh use and bag symptomatic plants into municipal trash rather than composting[^uw_pddc].

<a id="kapoor-seed-saving-isolation"></a>
Temperate tulsi reaches floral maturity quickly and can ripen viable winnowable seed in roughly `120 days` in warm climates, self-seeding where autumn frost holds off[^strictly_temperate]. Because bees cross-pollinate *O. × africanum* freely with other hoary and lemon basil accessions, grow at least `12` isolated plants if saving truer seed for subsequent seasons[^strictly_temperate].

---
[^grin_africanum]: [USDA ARS GRIN-Global — *Ocimum ×africanum* Lour. Taxon Detail](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=463843)
[^johnny_6021]: [Johnny's Selected Seeds — Kapoor Tulsi Holy Basil Seed (6021)](https://www.johnnyseeds.com/herbs/basil/holy-basil/kapoor-tulsi-holy-basil-basil-seed-6021.html)
[^strictly_temperate]: [Strictly Medicinal Seeds — Tulsi, Temperate Holy Basil (*O. africanum*)](https://strictlymedicinalseeds.com/product/tulsi-temperate-holy-basil-africanum-packet-of-50-seeds-organic/)
[^strictly_blog]: [Strictly Medicinal Seeds — Tulsi / Holy Basil Type Comparisons](https://blog.strictlymedicinalseeds.com/tulsi-holy-basil-type-comparisons/)
[^nparks_africanum]: [NParks Flora & Fauna Web — *Ocimum × africanum*](https://www.nparks.gov.sg/florafaunaweb/flora/5/7/5782)
[^ut_dm_2018]: [UT West Tennessee AgResearch — 2018 Basil Downy Mildew Trials PDF](https://westtn.tennessee.edu/wp-content/uploads/sites/35/2021/09/BasilTrialsResults11-30-18.pdf)
[^uw_pddc]: [UW-Madison PDDC — Basil Downy Mildew (D0015)](https://hort.extension.wisc.edu/articles/basil-downy-mildew/)
[^uconn_dm]: [UConn IPM — Downy Mildew of Basil](https://ipm.cahnr.uconn.edu/downy-mildew-of-basil/)
[^umn_dm]: [University of Minnesota Extension — Basil Downy Mildew](https://extension.umn.edu/agriculture/specialty-crops/vegetable-farming/disease-management/basil-downy-mildew)
