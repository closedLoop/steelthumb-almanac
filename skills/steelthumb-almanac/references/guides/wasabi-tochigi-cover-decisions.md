---
type: Guide
title: 'Wasabi: Tochigi shade and insect-cover decisions'
description: Interpret relative light and the low-tunnel tradeoff before selecting a cover.
status: draft
sources:
- id: ffpri-wasabi2011
  title: 栃木県林業センター — 畑ワサビ; in 森林総合研究所, 関東・中部地域で林地生産を目指す特用林産物の安定生産技術マニュアル, January 2011, pp. 63–66
  resource: https://www.ffpri.go.jp/pubs/various/documents/tokuyou-manual.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: combined-cover
    kind: recommendation
    statement: The manual combines a tunnel frame and black insect netting for shade and insect exclusion.
    applicability:
      conditions: Historical Tochigi Forestry Center field-wasabi branch in the FFPRI Kanto/Chubu forest-production
        manual (2011); prepared shaded soil, not a pot, flowing-water bed or soilless system.
    evidence:
    - source_id: ffpri-wasabi2011
      relation: supports
      locator: Printed p. 65, section 2-7 and figure 6
  - id: low-frame-tradeoff
    kind: recommendation
    statement: Its 50 cm tunnel height is associated with better insect exclusion but constrained leaf-stalk
      growth.
    applicability:
      conditions: Historical Tochigi Forestry Center field-wasabi branch in the FFPRI Kanto/Chubu forest-production
        manual (2011); prepared shaded soil, not a pot, flowing-water bed or soilless system.
    evidence:
    - source_id: ffpri-wasabi2011
      relation: supports
      locator: Printed p. 65, sections 2-7 and 4
    quantity:
      property: reported_tunnel_height
      value: 50
      unit: cm
      basis: Regional cover design with a stated growth tradeoff; not an optimum for all sites.
  - id: relative-light
    kind: recommendation
    statement: It gives approximately 70% relative illuminance compared with an open bare area.
    applicability:
      conditions: Historical Tochigi Forestry Center field-wasabi branch in the FFPRI Kanto/Chubu forest-production
        manual (2011); prepared shaded soil, not a pot, flowing-water bed or soilless system.
    evidence:
    - source_id: ffpri-wasabi2011
      relation: supports
      locator: Printed p. 65, section 2-7
    quantity:
      property: relative_illuminance
      value: 70
      unit: percent
      basis: Relative to bare open ground; not 70% shade, PAR, or a net product rating.
---

# Wasabi: Tochigi shade and insect-cover decisions

Use this alongside the [prepared-soil transplant task](../procedures/transplant-wasabi-tochigi-soil.md). Tree cover, site temperature, insect pressure and the intended harvested part are inputs to the decision; buying a net alone does not complete a growing system.

<a id="combined-cover"></a>
The manual combines **black insect netting over tunnel frames** for shading and exclusion.[^ffpri-wasabi2011] Figure 6 depicts closed ends. It discusses changing cover according to the overhead trees and local conditions, rather than prescribing one arrangement everywhere.

<a id="low-frame-tradeoff"></a>
A **50 cm frame height** is associated with stronger exclusion, but the manual also reports restricted leaf-stalk growth.[^ffpri-wasabi2011] Its taller-frame alternative is conditional on low insect pressure, not a universal yield claim. Confirm clearance as plants grow; do not sacrifice the intended leaf crop merely to copy a dimension.

<a id="relative-light"></a>
The stated **approximately 70% relative illuminance** is compared with an open bare area.[^ffpri-wasabi2011] It is **not 70% shade** or a named net rating. The section does not define sensor geometry or a monitoring schedule, so it is not a commissioned light-control specification. Do not substitute PAR or a lamp setting without a suitable measurement method.

Editorial inspection: distinguish physical crowding under the cover from insect feeding and from heat-associated decline. Inspect clearance, openings and actual plants before changing frame height or shading. Seek locally matched cover and climate guidance where the condition remains unclear; compare subsequent leaf growth and new damage after adjustment. Neither a net nor this observation sequence establishes a disease diagnosis.

The [source review](../sources/wasabi-tochigi-research.md) retains regional and historical limits. Complete net specification, ventilation, watering, measured light/temperature management and leaf-harvest performance still need site-specific evidence. [Wasabi hub](../crops/wasabi.md).

[^ffpri-wasabi2011]: [Tochigi Forestry Center, 畑ワサビ, FFPRI manual, January 2011, printed p. 65](https://www.ffpri.go.jp/pubs/various/documents/tokuyou-manual.pdf).
