---
type: Source
title: Broccoli raab research sources
description: Identity, distinct density branches and regional harvest scope.
status: draft
sources:
- id: rhs-raab
  title: RHS — Brassica rapa Ruvo Group
  resource: https://www.rhs.org.uk/plants/157220/brassica-rapa-ruvo-group/details
- id: johnnys-raab
  title: Johnny’s — Broccoli Rabe (Raab), Key Growing Information
  resource: https://www.johnnyseeds.com/growers-library/vegetables/broccoli/broccoli-raab-key-growing-information.html
- id: uf-raab
  title: James M. Stephens, UF/IFAS — Broccoli, Raab, HS566 (reviewed 2018), publisher-authored PDF mirrored
    by Growables
  resource: https://www.growables.org/informationVeg/documents/BroccoliRaab.pdf
- id: vda-raab2010
  title: Ugo Lini, Regione Autonoma Valle d’Aosta — I fiori, 1/2010, Cima di rapa section
  resource: https://www.regione.vda.it/gestione/riviweb/templates/aspx/informatorenew.aspx?pkArt=1156
- id: ingegnoli-quarantina
  title: Fratelli Ingegnoli — Cima di rapa Quarantina, product 1089
  resource: https://www.ingegnoli.it/ita/sementi/sementi-da-orto/cime-di-rapa/cima-di-rapa-quarantina.html
- id: franchi-sessantina
  title: Franchi Sementi — Cima di rapa Sessantina, VXO 41/4
  resource: https://franchisementi.it/prodotto/cima-di-rapa-sessantina-a-foglia-riccia-_-vxo_41-4/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: The Florida guide recommends fall, winter or very early spring sowing; later spring warmth
      accelerates bud opening.
    applicability:
      conditions: Historical UF/IFAS Florida guidance, reviewed 2018; not a global seasonal calendar.
    evidence:
    - source_id: uf-raab
      relation: supports
      locator: PDF page 1, Culture
  - id: density
    kind: descriptive
    statement: The Florida guide describes 12–15 plants per foot in rows 12–24 inches apart, unlike Johnny’s
      wider individual-plant spacing.
    applicability:
      conditions: Florida greens-production context; retained source difference, not merged with supplier
        route.
    evidence:
    - source_id: uf-raab
      relation: supports
      locator: PDF page 1, Culture
    quantity:
      property: linear_plant_density
      unit: plant/ft
      min: 12
      max: 15
      basis: Florida guide; its row spacing is 12–24 in.
---

# Broccoli raab research sources

Inspected 2026-09-28: RHS original plant description, conditions and cultivation; Johnny’s original raab-specific Culture, Diseases and Pests and Harvest; original UF/IFAS-authored HS566 text in a two-page Growables mirror. The UF publication endpoint failed, so current publisher availability was not confirmed. PDF attribution: James M. Stephens; original April 1994, revised August 2015, reviewed October 2018. No figures reproduced.

[Crop](../crops/broccoli-raab.md) · [Sowing](../procedures/sow-broccoli-raab.md) · [Harvest](../procedures/harvest-broccoli-raab.md).

<a id="season"></a>
The Florida guide recommends fall, winter or very early spring sowing; later spring warmth accelerates bud opening.[^uf-raab]

<a id="density"></a>
The Florida guide describes 12–15 plants per foot in rows 12–24 inches apart, unlike Johnny’s wider individual-plant spacing.[^uf-raab]

The differing densities may concern different harvest systems, but that explanation is not verified. Neither is adopted as universally optimal. Source age and regional applicability limit the Florida branch; modern named-selection evidence is a follow-up priority. RHS mature-size/time and hardiness fields are not used as crop maturity or survival guarantees. Johnny’s transplant route remains distinct and is not authored here. Chemical controls, yield and comparative quality claims are withheld.

Also inspected Johnny’s Spring Raab product 137 description and Growing Information. Its generic mini-broccoli sowing block differs from the dedicated raab guidance; no numerical setting from that block was silently substituted. The dedicated raab page owns the maintained direct-sowing route. Product-derived maturity and harvest-window claims remain unadopted pending named-route review: [Spring Raab product page](https://www.johnnyseeds.com/vegetables/broccoli/mini-broccoli/spring-raab-broccoli-seed-137.html).

Italy-specific selections, local nutrients, container/protected systems and soilless/microgreen routes remain open research tasks. This is source inspection, not a firsthand growing outcome.


[^rhs-raab]: [RHS — Brassica rapa Ruvo Group](https://www.rhs.org.uk/plants/157220/brassica-rapa-ruvo-group/details).
[^johnnys-raab]: [Johnny’s — Broccoli Rabe (Raab), Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/broccoli/broccoli-raab-key-growing-information.html).
[^uf-raab]: [James M. Stephens, UF/IFAS — Broccoli, Raab, HS566 (reviewed 2018), publisher-authored PDF mirrored by Growables](https://www.growables.org/informationVeg/documents/BroccoliRaab.pdf).


<a id="italy"></a>
## Italian regional and supplier follow-up

Inspected 2026-09-28: Ugo Lini’s 2010 regional article, Cima di rapa section; Ingegnoli original product HTML after reader failure; Franchi original code/title, Italian and English descriptions and month list. The [comparison guide](../guides/raab-italian-seasonal-routes.md) owns regional guidance and links the named records.[^vda-raab2010][^ingegnoli-quarantina][^franchi-sessantina]

Ingegnoli’s two cutting descriptions remain unresolved; no guaranteed regrowth or comparative earliness adopted. Franchi’s English day count lacks an explicit start event. The regional article is historical and not a current replicated trial. Its pest-free, frost-tolerance, nutrient/health, storage, yield and biofumigation claims were not adopted. No images, embedded packet panels or linked catalog PDFs used. Calendars differ by source and selection; none establishes worldwide suitability.

[^vda-raab2010]: [Ugo Lini, Regione Autonoma Valle d’Aosta — I fiori, 1/2010, Cima di rapa section](https://www.regione.vda.it/gestione/riviweb/templates/aspx/informatorenew.aspx?pkArt=1156).

[^ingegnoli-quarantina]: [Fratelli Ingegnoli — Cima di rapa Quarantina, product 1089](https://www.ingegnoli.it/ita/sementi/sementi-da-orto/cime-di-rapa/cima-di-rapa-quarantina.html).

[^franchi-sessantina]: [Franchi Sementi — Cima di rapa Sessantina, VXO 41/4](https://franchisementi.it/prodotto/cima-di-rapa-sessantina-a-foglia-riccia-_-vxo_41-4/).
