---
type: Source
title: Mustard greens research sources
description: Leaf-purpose identity, regional timing and retained harvest branches.
status: draft
sources:
- id: rhs-mustard
  title: RHS — Brassica juncea
  resource: https://www.rhs.org.uk/plants/157185/brassica-juncea/details
- id: usu-mustard2020
  title: Daniel Drost, Utah State University — How to Grow Mustard in Your Garden (April 2020)
  resource: https://extension.usu.edu/yardandgarden/research/mustard-in-the-garden
- id: msu-mustard
  title: Mississippi State University Extension — Mustard Greens
  resource: https://extension.msstate.edu/lawn-and-garden/vegetable-gardens/mustard-greens
- id: ja-karashina2022
  title: 'Jiro Narimatsu, JA Atsugi — Karashina: enjoy the pungency (June 2022)'
  resource: https://www.ja-atsugi.or.jp/learn/garden/kateisaien/2022/06.html
- id: takii-akaoba
  title: Takii — Aka Ōba Takana (赤大葉高菜), variety catalog
  resource: https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000547
- id: prota-mustard2007
  title: R.R. Schippers and N.A. Mnzava — Brassica juncea, PROTA4U (2007)
  resource: https://prota.prota4u.org/protav8.asp?p=Brassica+juncea
- id: starke-florida2022
  title: Starke Ayres — Mustard Spinach Florida Broadleaf, packaging proof (06-06-2022)
  resource: https://www.starkeayres.com/uploads/files/MUSTARD-SPINACH-FLORIDA-BROADLEAF.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: mississippi
    kind: descriptive
    statement: Mississippi Extension sows mustard 4–6 weeks before the last spring frost and 6–8 weeks
      before the first autumn frost.
    applicability:
      conditions: Mississippi regional mustard-greens guidance; not substituted for a Utah or global calendar.
    evidence:
    - source_id: msu-mustard
      relation: supports
      locator: Opening growing paragraphs
    quantity:
      property: spring_sowing_lead
      unit: week
      min: 4
      max: 6
      basis: Before last spring frost; fall lead 6–8 weeks before first frost.
---

# Mustard greens research sources

Inspected 2026-09-28: RHS original Brassica juncea description; Daniel Drost’s April 2020 USU original cultivation, problem table, harvest and FAQ text; Mississippi Extension original growing and variety paragraphs. No cultivar packets or linked trials inspected.

[Crop](../crops/mustard-greens.md) · [Utah sowing](../procedures/sow-mustard-greens.md) · [Leaf picking](../procedures/harvest-mustard-greens.md).

<a id="mississippi"></a>
Mississippi Extension sows mustard 4–6 weeks before the last spring frost and 6–8 weeks before the first autumn frost.[^msu-mustard]

USU’s summary and detailed spring sowing windows differ. Their timing is not averaged or replaced with Mississippi’s schedule. USU’s 2-inch-above-soil cut and Mississippi’s approximate inch-from-crown cut use different reference points; neither is the maintained individual-leaf task. Regional cultivar lists include broad common-name groupings and do not prove all listed selections are B. juncea.

The RHS identity page’s size/time fields are not harvest maturity or container sizing. Its common-name list is not used to collapse distinct crop identities. Fertilizer product volume, compost wording, yield, storage, nutrition and pesticide directions are not imported. A current named packet and local nutrient/season plan remain priority evidence. No garden observations or efficacy outcomes supplied.


[^rhs-mustard]: [RHS — Brassica juncea](https://www.rhs.org.uk/plants/157185/brassica-juncea/details).
[^usu-mustard2020]: [Daniel Drost, Utah State University — How to Grow Mustard in Your Garden (April 2020)](https://extension.usu.edu/yardandgarden/research/mustard-in-the-garden).
[^msu-mustard]: [Mississippi State University Extension — Mustard Greens](https://extension.msstate.edu/lawn-and-garden/vegetable-gardens/mustard-greens).


<a id="japan"></a>
## Japanese harvest-purpose branches

Inspected 2026-09-28: JA Atsugi original Japanese article by Jiro Narimatsu, updated June 2022, especially thinning, management, pest exclusion and harvest; Takii original Aka Ōba Takana characteristics and cultivation text, retrieved as correctly decoded publisher HTML. The [size-choice guide](../guides/mustard-japanese-harvest-sizes.md) and [named cultivar](../cultivars/mustard-aka-oba-takana.md) own the adopted claims.[^ja-karashina2022][^takii-akaoba]

JA figures and Takii regional calendar imagery were not inspected or adopted. No fertilizer, pesticide, medical/nutritional, yield or resistance claim imported. JA’s crop-height cue and Takii’s bed width are retained with their measurement basis. These sources support different purposes and stock; they do not resolve every discrepancy in the US regional route.

[^ja-karashina2022]: [Jiro Narimatsu, JA Atsugi — Karashina: enjoy the pungency (June 2022)](https://www.ja-atsugi.or.jp/learn/garden/kateisaien/2022/06.html).

[^takii-akaoba]: [Takii — Aka Ōba Takana (赤大葉高菜), variety catalog](https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000547).


<a id="africa"></a>
## African production and South African packet evidence

Inspected 2026-09-28: original PROTA4U publisher HTML, including identity/distribution, propagation, management, harvest and article attribution. The article credits R.R. Schippers and N.A. Mnzava (2007). Browser extraction failed; publisher HTML was retrieved directly. The [African production guide](../guides/mustard-african-leaf-production.md) owns the adopted facts. Underlying trials were not inspected. No fertilizer recipe, pesticide, medicinal, yield or preservation claim adopted.[^prota-mustard2007]

Inspected the complete single-page Starke Ayres PDF visually and as extracted text. It is a dated packaging proof, not confirmation of a current retail label. The [Florida Broadleaf profile](../cultivars/mustard-florida-broadleaf.md) retains the supported instructions and limitations. Images were inspected only to interpret the panels; no artwork is reproduced.[^starke-florida2022]

PROTA labels its text CC BY-NC-SA 3.0 Netherlands and excludes illustrations from that license. This bundle records independently worded factual notes with attribution; it does not import the article text or illustrations under the bundle's MIT license.

[^prota-mustard2007]: [R.R. Schippers and N.A. Mnzava — Brassica juncea, PROTA4U (2007)](https://prota.prota4u.org/protav8.asp?p=Brassica+juncea).

[^starke-florida2022]: [Starke Ayres — Mustard Spinach Florida Broadleaf, packaging proof (06-06-2022)](https://www.starkeayres.com/uploads/files/MUSTARD-SPINACH-FLORIDA-BROADLEAF.pdf).
