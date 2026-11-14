---
type: Source
title: Asparagus research sources
description: Inspected Minnesota and UK guidance, retained differences and container limits.
status: draft
sources:
- id: umn-asparagus-home2026
  title: Tong, Schuh, MacKenzie and Klodd — Growing asparagus in home gardens, UMN (reviewed 2026)
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-asparagus
- id: umn-asparagus-plant2023
  title: Klodd, Fritz, Tong and Hoidal — Planting asparagus, UMN (reviewed 2023)
  resource: https://extension.umn.edu/agriculture/specialty-crops/vegetable-farming/planting-asparagus
- id: umn-asparagus-harvest2023
  title: Klodd, Fritz, Tong and Hoidal — Harvesting asparagus, UMN (reviewed 2023)
  resource: https://extension.umn.edu/agriculture/specialty-crops/vegetable-farming/harvesting-asparagus
- id: rhs-asparagus
  title: RHS — How to grow asparagus
  resource: https://www.rhs.org.uk/vegetables/asparagus/grow-your-own
- id: cfia-millennium
  title: CFIA — Guelph Millennium variety description (modified 2023-09-18)
  resource: https://active.inspection.gc.ca/english/plaveg/pbrpov/cropreport/asp/app00002484e.shtml
- id: guelph-millennium2019
  title: University of Guelph Research Innovation — Stalk Market Success (2019-10-09)
  resource: https://www.uoguelph.ca/research/innovation/news/2019/10/stalk-market-success
- id: johnnys-millennium
  title: Johnny’s Selected Seeds — Millennium F1 asparagus seed, product 3455
  resource: https://www.johnnyseeds.com/vegetables/asparagus/millennium-f1-asparagus-seed-3455.html
- id: uragami-asparagus2016
  title: Uragami et al. — Productive Differences between Male and Female Plants in White Asparagus Production
    Using the Rootstock-planting Forcing Culture Technique (2016)
  resource: https://www.jstage.jst.go.jp/article/hortj/85/4/85_MI-115/_html/-char/en
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: container
    kind: recommendation
    statement: RHS specifies one crown per pot at least 30 cm wide and deep, in good-quality peat-free
      compost.
    applicability:
      conditions: RHS UK asparagus container guidance; pot branch, not a trial-derived optimum or a Minnesota
        winter prescription.
    evidence:
    - source_id: rhs-asparagus
      relation: supports
      locator: Growing asparagus in pots
    quantity:
      property: minimum_pot_width
      unit: cm
      value: 30
      basis: Minimum depth also 30 cm; one crown per pot.
  - id: pot-care
    kind: descriptive
    statement: RHS calls for regular watering, support, balanced liquid feed during growth and spring
      topdressing for potted asparagus; it cautions that pot crops are shorter-lived and lighter-yielding
      than ground plantings.
    applicability:
      conditions: RHS UK asparagus container guidance; pot branch, not a trial-derived optimum or a Minnesota
        winter prescription.
    evidence:
    - source_id: rhs-asparagus
      relation: supports
      locator: Growing asparagus in pots
---

# Asparagus research sources

Inspected 2026-09-28: UMN original home-garden article (reviewed 2026), commercial planting and harvesting articles (reviewed 2023), and RHS original growing guide. Read relevant identity, planting, maintenance, harvest and problem text. No cultivar trials, linked disease pages or seed packets inspected.

[Crop](../crops/asparagus.md) · [Crown planting](../procedures/plant-asparagus-crowns.md) · [Care](../procedures/care-for-asparagus.md) · [Harvest](../procedures/harvest-asparagus.md).

<a id="young-stands"></a>
## Young-stand and planting differences

The commercial harvest article permits up to a week of picking a year after planting; the home article withholds that year's harvest. The maintained home task uses the latter, without claiming the former is disproved.[^umn-asparagus-home2026][^umn-asparagus-harvest2023]

UMN's field planting is head-to-toe; RHS spreads roots over a mound and initially leaves bud tips visible. Their row geometry and soil covering also differ. They are not averaged into one prescription. The maintained establishment task owns the UMN field branch.[^umn-asparagus-plant2023][^rhs-asparagus]

## Container evidence

<a id="container"></a>
RHS specifies one crown per pot at least 30 cm wide and deep, in good-quality peat-free compost.[^rhs-asparagus]

<a id="pot-care"></a>
RHS calls for regular watering, support, balanced liquid feed during growth and spring topdressing for potted asparagus; it cautions that pot crops are shorter-lived and lighter-yielding than ground plantings.[^rhs-asparagus]

This is partial evidence, not a complete pot procedure. Current nutrient-product instructions, crown placement in the pot, drainage and winter exposure need an applicable route before use. A printed minimum dimension is not an optimum yield claim. Fabric bags and controlled systems remain unassessed.

The source articles share institutional authorship and are not independent trials. No nutrition, preservation, pesticide, comparative cultivar performance or field-outcome claim adopted. Seed starting and white/blanched asparagus remain separate research tasks.


[^umn-asparagus-home2026]: [Tong, Schuh, MacKenzie and Klodd — Growing asparagus in home gardens, UMN (reviewed 2026)](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-asparagus).
[^umn-asparagus-plant2023]: [Klodd, Fritz, Tong and Hoidal — Planting asparagus, UMN (reviewed 2023)](https://extension.umn.edu/agriculture/specialty-crops/vegetable-farming/planting-asparagus).
[^umn-asparagus-harvest2023]: [Klodd, Fritz, Tong and Hoidal — Harvesting asparagus, UMN (reviewed 2023)](https://extension.umn.edu/agriculture/specialty-crops/vegetable-farming/harvesting-asparagus).
[^rhs-asparagus]: [RHS — How to grow asparagus](https://www.rhs.org.uk/vegetables/asparagus/grow-your-own).


<a id="millennium"></a>
## Millennium identity and seed nursery

Inspected 2026-09-28: CFIA original variety record, including description, breeding history, test design and HTML comparison tables; University of Guelph original 2019 research-office article; Johnny’s original product 3455 page, including Growing Information. The [cultivar](../cultivars/asparagus-guelph-millennium.md) and [seed-start reference](../guides/asparagus-millennium-seed-start.md) own the adopted claims.[^cfia-millennium][^guelph-millennium2019][^johnnys-millennium]

CFIA describes Cambridge, Ontario tests in 2000–2001. Its stem-count and stem-length measurements are not edible spear yield or a temperature limit. No yield comparison, rust efficacy, legal-rights interpretation or universal survival claim adopted. Guelph’s institutional news provides breeding context, not a trial dataset. Linked videos and freezing-tolerance studies remain uninspected.

Johnny’s gives pH 7.2 or higher; UMN home guidance prefers 6.5–7.0. These are not averaged. Its first-year limited-harvest advice also differs from the maintained home-garden gate. The supplier's warm-region warning is not evidence of one global dormancy threshold. Quantified climate requirements remain unresolved.[^johnnys-millennium][^umn-asparagus-home2026]

The Guelph 2012 page was discovered but browser retrieval failed; no claim here relies on it. The inspected 2019 article supplies the adopted breeding context instead.

[^cfia-millennium]: [CFIA — Guelph Millennium variety description (modified 2023-09-18)](https://active.inspection.gc.ca/english/plaveg/pbrpov/cropreport/asp/app00002484e.shtml).

[^guelph-millennium2019]: [University of Guelph Research Innovation — Stalk Market Success (2019-10-09)](https://www.uoguelph.ca/research/innovation/news/2019/10/stalk-market-success).

[^johnnys-millennium]: [Johnny’s Selected Seeds — Millennium F1 asparagus seed, product 3455](https://www.johnnyseeds.com/vegetables/asparagus/millennium-f1-asparagus-seed-3455.html).


<a id="white-forcing"></a>
## Japanese white-asparagus forcing experiment

Inspected 2026-09-28: Uragami et al. (2016), The Horticulture Journal 85(4), 322–330, DOI 10.2503/hortj.MI-115. Read original full-text methods and results; visually inspected Table 2 at its original image resolution after browser image retrieval failed and direct publisher retrieval succeeded. The [forcing evidence guide](../guides/asparagus-japanese-white-forcing-evidence.md) owns adopted claims.[^uragami-asparagus2016]

Remaining tables and figures were not visually inspected; no site-specific chilling threshold, yield forecast or stock-recovery protocol adopted. The forcing paragraph's date-to-sex wording is ambiguous relative to the digging design; exact group planting dates are withheld pending clarification. The source's references are research leads, not independently inspected evidence. No new trial or field report has been created.

[^uragami-asparagus2016]: [Uragami et al. — Productive Differences between Male and Female Plants in White Asparagus Production Using the Rootstock-planting Forcing Culture Technique (2016)](https://www.jstage.jst.go.jp/article/hortj/85/4/85_MI-115/_html/-char/en).
