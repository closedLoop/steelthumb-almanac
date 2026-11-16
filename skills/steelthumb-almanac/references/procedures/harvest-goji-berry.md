---
type: Procedure
title: Harvest, dry, and troubleshoot goji berry
description: Separate Solanaceae collar/root rot, powdery mildew (Arthrocladiella mougeotii), and eriophyid gall mites (Aceria spp.), prune and dig suckers cautiously, pick without bruising/blackening, and tray-dry at low heat.
status: draft
sources:
- id: usu-goji
  title: 'Utah State University Extension — Goji in the Garden'
  resource: https://extension.usu.edu/yardandgarden/research/goji-in-the-garden.pdf
- id: uarizona-goji
  title: 'University of Arizona Cooperative Extension — Goji Berries (AZ Backyard Gardener #218)'
  resource: https://extension.arizona.edu/sites/default/files/attachment/GogiBerries.pdf
- id: rhs-goji
  title: 'RHS — Goji berries'
  resource: https://www.rhs.org.uk/fruit/goji-berries/grow-your-own
- id: ars-fusarium
  title: 'USDA-ARS (Xu et al., 2024) — Fusarium redolens goji root rot'
  resource: https://www.ars.usda.gov/research/publications/publication/?seqNo115=399367
- id: sun-fusarium
  title: 'Sun et al. (2024) — First report of root rot of goji (Lycium barbarum) caused by Fusarium sambucinum'
  resource: https://oajournals.fupress.net/index.php/pm/article/view/15146
- id: oo-anthracnose
  title: 'Oo et al. (2016) — Colletotrichum fioriniae anthracnose and oomycete/mildew threats on Lycium chinense'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5287167/
- id: yeh-mildew
  title: 'Yeh et al. (2021) — Arthrocladiella mougeotii powdery mildew on Lycium chinense'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7788129/
- id: usu-mildew
  title: 'Utah State University IPM — Powdery Mildew'
  resource: https://extension.usu.edu/planthealth/ipm/notes_orn/list-flowers/powdery-mildew
- id: li-pallida
  title: 'Li et al. (2019) — Artificial defoliation management for Aceria pallida gall mite on goji'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6404653/
- id: fatchurrahman-bruise
  title: 'Fatchurrahman et al. (2024) — Defective, bruised, and mold-damaged fresh goji berry classification'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11545047/
- id: jian-drying
  title: 'Jian et al. (2025) — Effects of drying methods (40-60 degC, freeze, vacuum-microwave) on goji carotenoids and polysaccharides'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12466303/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: investigate
    kind: recommendation
    statement: 'Diagnose four distinct goji disorders cleanly before spraying or watering more: (1) sudden wilt, missing fibrous roots, and dark-brown inner root vascular staining signal Fusarium (F. redolens, F. sambucinum) or Phytophthora collar/root rot—halt excess water and remove diseased crowns rather than fertilizing; (2) raised pimply green/black leaf galls point to microscopic eriophyid gall mites (Aceria kuko or A. pallida), managed with 2% dormant/pre-leaf oil, < 90 degF 0.5% oil/soap/sulfur, Solanaceae weed removal, or timed artificial defoliation; (3) white summer leaf powder signals Arthrocladiella mougeotii mildew, eased by thinning canopy airflow and stopping evening sprinklers; (4) dark sunken fruit spots vs. flower-end flattening separate Colletotrichum fioriniae anthracnose from calcium-transport blossom-end rot.'
    applicability:
      conditions: 'Wait until ambient temperature drops below 90 degF before applying sulfur sprays.'
    evidence:
    - source_id: ars-fusarium
      relation: supports
      locator: 'Fusarium redolens dark brown vascular root staining and fibrous root loss'
    - source_id: sun-fusarium
      relation: supports
      locator: 'Fusarium sambucinum and Phytophthora nicotianae root/collar rot'
    - source_id: usu-goji
      relation: supports
      locator: 'Gall mite oil/soap/sulfur (< 90 degF), blossom end rot, and mildew'
    - source_id: li-pallida
      relation: supports
      locator: 'Aceria pallida gall mite artificial defoliation management'
    - source_id: yeh-mildew
      relation: supports
      locator: 'Arthrocladiella mougeotii white powdery mycelium on Lycium leaves'
    - source_id: usu-mildew
      relation: supports
      locator: 'Canopy thinning and sulfur (< 90 degF) / overhead sprinkler avoidance'
    - source_id: oo-anthracnose
      relation: supports
      locator: 'Colletotrichum fioriniae fruit anthracnose on Lycium chinense'
  - id: sucker-and-branch-pruning
    kind: recommendation
    statement: 'Allow unrestricted canopy establishment in year 1, dig or slice out unwanted root suckers from year 3 onward, and adapt cane pruning to local fruiting wood habits: dormant shorten vigorous side shoots (6 to 18 in) and summer-tip young leaders by 2 to 3 inches where current-year wood fruits strongly (Utah/Arizona), or limit pruning to light late-winter crossing/deadwood thinning if fruiting predominantly on previous-year wood (UK).'
    quantity:
      property: summer_tip_pinch_length
      min: 2
      max: 3
      unit: in
    applicability:
      conditions: 'Year 2 onward; also prune lower shoots upward slightly to elevate berries above splashed soil.'
    evidence:
    - source_id: usu-goji
      relation: supports
      locator: 'Pruning (yr 2+, 6-18 in dormant lateral trim, 2-3 in summer tip, yr 3+ sucker removal)'
    - source_id: uarizona-goji
      relation: supports
      locator: 'Year 3-4 suckering and current-year fruiting'
    - source_id: rhs-goji
      relation: qualifies
      locator: 'Light winter pruning preserving previous-year wood'
  - id: non-bruising-sideways-or-shake
    kind: recommendation
    statement: 'Avoid pinching or squeezing ripe fresh berries (~35 days after bloom), because compressed peel cells rapidly oxidize and turn black and mold-prone; pick gently by pulling sideways from the pedicel into shallow padded trays or gently shake ripe fruit onto a clean sheet spread beneath canes, never piling berries deep.'
    quantity:
      property: days_from_bloom_to_harvest
      value: 35
      unit: d
    applicability:
      conditions: 'Harvest cool morning fruit roughly weekly across summer-autumn flushes; refrigerate fresh fruit up to ~2 weeks if unbruised.'
    evidence:
    - source_id: usu-goji
      relation: supports
      locator: 'Harvest (~35 d post-bloom, pull sideways, bruising turns black, ~2 wk fridge)'
    - source_id: rhs-goji
      relation: supports
      locator: 'Gently shake onto clean sheet beneath canes to prevent blackening'
    - source_id: fatchurrahman-bruise
      relation: supports
      locator: 'Mechanical bruising, black spots, peel defects, and rapid mold decay'
  - id: tray-drying-temperature
    kind: recommendation
    statement: 'Keep fresh berries in shallow single layers and dry promptly rather than leaving bruised fruit stacked: garden dehydrators dry berries at ~105 degF (~3 days) or outdoor sun trays covered with netting, while commercial 40 to 60 degC hot-air or vacuum-microwave protocols preserve zeaxanthin dipalmitate and goji polysaccharides cleanly.'
    quantity:
      property: home_dehydrator_temperature
      value: 105
      unit: degF
    applicability:
      conditions: 'Drying duration (~3 days at 105 degF home dehydrator) varies with ambient humidity and berry size.'
    evidence:
    - source_id: usu-goji
      relation: supports
      locator: 'Drying (105 degF ~3 days or netted sun trays)'
    - source_id: jian-drying
      relation: supports
      locator: 'Hot-air 40/50/60 degC vs. vacuum-microwave carotenoid and polysaccharide retention'
  relations:
  - predicate: applies_to
    target: /crops/goji-berry.md
---

# Harvest, dry, and troubleshoot goji berry

Scout [goji berry](../crops/goji-berry.md) canopies to separate wet-soil Solanaceae root rot from dry-weather mildew or *Aceria* gall mites, prune conservatively until local fruiting-wood habit is confirmed, harvest without crushing or bruising delicate skins, and dry immediately in single-layer trays.

## Root-rot, mildew, and gall-mite diagnostics

<a id="investigate"></a>
Diagnose four distinct goji disorders cleanly before spraying or watering more: (1) sudden wilt, missing fibrous roots, and dark-brown inner root vascular staining signal *Fusarium* (*F. redolens*, *F. sambucinum*) or *Phytophthora* collar/root rot—halt excess water and remove diseased crowns rather than fertilizing;[^ars-fusarium][^sun-fusarium] (2) raised pimply green/black leaf galls point to microscopic eriophyid gall mites (*Aceria kuko* or *A. pallida*), managed with 2% dormant/pre-leaf oil, < 90 °F 0.5% oil/soap/sulfur, Solanaceae weed removal, or timed artificial defoliation;[^usu-goji][^li-pallida] (3) white summer leaf powder signals *Arthrocladiella mougeotii* mildew, eased by thinning canopy airflow and stopping evening sprinklers;[^yeh-mildew][^usu-mildew] (4) dark sunken fruit spots vs. flower-end flattening separate *Colletotrichum fioriniae* anthracnose from calcium-transport blossom-end rot.[^oo-anthracnose][^usu-goji]

## Sucker management and pruning by climate

<a id="sucker-and-branch-pruning"></a>
Allow unrestricted canopy establishment in year 1, dig or slice out unwanted root suckers from year 3 onward, and adapt cane pruning to local fruiting wood habits: dormant shorten vigorous side shoots (6 to 18 in) and summer-tip young leaders by 2 to 3 inches where current-year wood fruits strongly (Utah/Arizona),[^usu-goji][^uarizona-goji] or limit pruning to light late-winter crossing/deadwood thinning if fruiting predominantly on previous-year wood (UK).[^rhs-goji]

## Gentle non-crushing harvest (preventing black oxidation)

<a id="non-bruising-sideways-or-shake"></a>
Avoid pinching or squeezing ripe fresh berries (~35 days after bloom), because compressed peel cells rapidly oxidize and turn black and mold-prone;[^usu-goji][^fatchurrahman-bruise] pick gently by pulling sideways from the pedicel into shallow padded trays[^usu-goji] or gently shake ripe fruit onto a clean sheet spread beneath canes, never piling berries deep.[^rhs-goji] Unbruised fresh berries keep up to ~2 weeks refrigerated.[^usu-goji]

## Single-layer tray drying

<a id="tray-drying-temperature"></a>
Keep fresh berries in shallow single layers and dry promptly rather than leaving bruised fruit stacked: garden dehydrators dry berries at ~105 °F (~3 days) or outdoor sun trays covered with netting,[^usu-goji] while commercial 40 to 60 °C hot-air or vacuum-microwave protocols preserve zeaxanthin dipalmitate and goji polysaccharides cleanly.[^jian-drying]

[^usu-goji]: [Utah State University Extension — Goji in the Garden](https://extension.usu.edu/yardandgarden/research/goji-in-the-garden.pdf).
[^uarizona-goji]: [University of Arizona Cooperative Extension — Goji Berries (AZ Backyard Gardener #218)](https://extension.arizona.edu/sites/default/files/attachment/GogiBerries.pdf).
[^rhs-goji]: [RHS — Goji berries](https://www.rhs.org.uk/fruit/goji-berries/grow-your-own).
[^ars-fusarium]: [USDA-ARS (Xu et al., 2024) — Fusarium redolens goji root rot](https://www.ars.usda.gov/research/publications/publication/?seqNo115=399367).
[^sun-fusarium]: [Sun et al. (2024) — First report of root rot of goji (Lycium barbarum) caused by Fusarium sambucinum](https://oajournals.fupress.net/index.php/pm/article/view/15146).
[^oo-anthracnose]: [Oo et al. (2016) — Colletotrichum fioriniae anthracnose and oomycete/mildew threats on Lycium chinense](https://pmc.ncbi.nlm.nih.gov/articles/PMC5287167/).
[^yeh-mildew]: [Yeh et al. (2021) — Arthrocladiella mougeotii powdery mildew on Lycium chinense](https://pmc.ncbi.nlm.nih.gov/articles/PMC7788129/).
[^usu-mildew]: [Utah State University IPM — Powdery Mildew](https://extension.usu.edu/planthealth/ipm/notes_orn/list-flowers/powdery-mildew).
[^li-pallida]: [Li et al. (2019) — Artificial defoliation management for Aceria pallida gall mite on goji](https://pmc.ncbi.nlm.nih.gov/articles/PMC6404653/).
[^fatchurrahman-bruise]: [Fatchurrahman et al. (2024) — Defective, bruised, and mold-damaged fresh goji berry classification](https://pmc.ncbi.nlm.nih.gov/articles/PMC11545047/).
[^jian-drying]: [Jian et al. (2025) — Effects of drying methods (40-60 degC, freeze, vacuum-microwave) on goji carotenoids and polysaccharides](https://pmc.ncbi.nlm.nih.gov/articles/PMC12466303/).
