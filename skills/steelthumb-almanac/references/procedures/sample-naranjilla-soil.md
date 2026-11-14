---
type: Procedure
title: Collect a naranjilla field-soil sample
description: A source-specific composite sampling task to support laboratory interpretation before nutrient
  planning.
status: draft
sources:
- id: iniap-nutrition
  title: Franklin Valverde, Félix Bastidas and Jamil Cartagena — chapter 5, Nutrición, abonamiento y fertilización
    de la naranjilla; INIAP Manual Técnico 77, first edition 2010
  resource: https://repositorio.iniap.gob.ec/bitstreams/fdfc6fcb-7e28-4996-94d9-6b143adcec5c/download
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: zones
    kind: recommendation
    statement: INIAP divides nonuniform ground into separate sampling lots, including differences such
      as flat and sloping areas.
    applicability:
      conditions: INIAP 2010 Ecuadorian soil-grown naranjilla guidance; receiving laboratory and local
        interpretation must suit the site and sampling method.
    evidence:
    - source_id: iniap-nutrition
      relation: supports
      locator: Toma de muestras de suelo para su análisis, printed p. 58 / PDF p. 18
  - id: subsamples
    kind: recommendation
    statement: Within each lot, INIAP collects 20 subsamples along a zigzag covering the area.
    applicability:
      conditions: INIAP 2010 Ecuadorian soil-grown naranjilla guidance; receiving laboratory and local
        interpretation must suit the site and sampling method.
    evidence:
    - source_id: iniap-nutrition
      relation: supports
      locator: Toma de muestras de suelo para su análisis, printed p. 58 / PDF p. 18
    quantity:
      property: soil_subsamples_per_lot
      unit: count
      value: 20
      basis: Source field-lot composite method; not automatically a small-container sampling rule.
  - id: depth
    kind: recommendation
    statement: The spade method samples soil to 20 cm depth.
    applicability:
      conditions: INIAP 2010 Ecuadorian soil-grown naranjilla guidance; receiving laboratory and local
        interpretation must suit the site and sampling method.
    evidence:
    - source_id: iniap-nutrition
      relation: supports
      locator: Toma de muestras de suelo para su análisis, printed p. 59 / PDF p. 19
    quantity:
      property: soil_sampling_depth
      unit: cm
      value: 20
      basis: Source V-hole spade method, field soil; keep consistent across a composite.
  - id: mix
    kind: recommendation
    statement: INIAP combines the subsamples in a clean, dry bucket and mixes them thoroughly.
    applicability:
      conditions: INIAP 2010 Ecuadorian soil-grown naranjilla guidance; receiving laboratory and local
        interpretation must suit the site and sampling method.
    evidence:
    - source_id: iniap-nutrition
      relation: supports
      locator: Toma de muestras de suelo para su análisis, printed p. 59 / PDF p. 19
  - id: mass
    kind: recommendation
    statement: INIAP takes 1 kg of the mixed soil for the laboratory sample.
    applicability:
      conditions: INIAP 2010 Ecuadorian soil-grown naranjilla guidance; receiving laboratory and local
        interpretation must suit the site and sampling method.
    evidence:
    - source_id: iniap-nutrition
      relation: supports
      locator: Toma de muestras de suelo para su análisis, printed p. 59 / PDF p. 19
    quantity:
      property: composite_soil_sample_mass
      unit: kg
      value: 1
      basis: INIAP laboratory submission described in 2010; confirm receiving laboratory requirements.
  relations:
  - predicate: applies_to
    target: /crops/naranjilla.md
---

# Collect a naranjilla field-soil sample

Use for a soil-grown [naranjilla / lulo](../crops/naranjilla.md) field or garden area when its receiving laboratory accepts this method. The task ends with a labeled, representative sample and site record, not a fertilizer prescription. It is not a hydroponic solution, potting-medium or leaf-tissue sampling method.

Before collecting, contact the laboratory for its current sampling depth, sample quantity, packaging, drying/shipping and requested analyses. If these differ from the INIAP method below, use the laboratory's complete method and record the difference; do not combine methods without telling the interpreter. Have clean sampling tools, a clean dry bucket, accepted sample containers, labels and a site sketch ready. These preparation and recordkeeping steps are editorial implementation.

## Separate and sample the lots

<a id="zones"></a>
INIAP divides nonuniform ground into separate sampling lots, including differences such as flat and sloping areas.[^iniap-nutrition]

<a id="subsamples"></a>
Within each lot, INIAP collects 20 subsamples along a zigzag covering the area.[^iniap-nutrition]

<a id="depth"></a>
The spade method samples soil to 20 cm depth.[^iniap-nutrition]

Sketch the lots and give each a distinct identifier. Keep each lot's soil separate throughout collection. Follow the zigzag through the lot rather than collecting only near an entrance or a single vigorous plant. Remove surface vegetation at each point, open a V-shaped hole to the stated depth and take a soil slice from a side, retaining a consistent slice through that depth. The source also permits a soil auger reaching the required depth. Do not quietly mix depths or add a visibly different area to complete the count.

## Combine and label

<a id="mix"></a>
INIAP combines the subsamples in a clean, dry bucket and mixes them thoroughly.[^iniap-nutrition]

<a id="mass"></a>
INIAP takes 1 kg of the mixed soil for the laboratory sample.[^iniap-nutrition]

Mix one lot at a time, then place its representative portion in the laboratory's accepted container. The historical INIAP instruction uses a plastic bag; packaging and handling for a different laboratory remain its decision. Keep the lot identifier on both the sample and record.

The source asks for sampling date, site identification/location and elevation, sample identifier, area, previous and present crop, fertilizer history and topography. Supply the locally relevant submission fields and retain a private copy; personal contact/location records belong in the grower's records, not the reusable almanac.

## Check and follow through

Before dispatch, match each label to its lot and record; check collection depth, subsample count, sample mass and handling against the agreed method. If lots were mixed or a label is uncertain, recollect rather than interpreting an ambiguous composite. Record deviations and ask the laboratory whether they compromise interpretation.

When results arrive, retain the test method, units and sampling date. Ask for crop- and site-appropriate interpretation that distinguishes nutrient amounts from fertilizer product amounts. The [nutrition decision guide](../guides/naranjilla-nutrition-decisions.md) explains why the historical table is not a universal dose. Sampling establishes neither a diagnosis nor a measured garden outcome here. [Source audit](../sources/naranjilla-nutrition-research.md).


[^iniap-nutrition]: [Franklin Valverde, Félix Bastidas and Jamil Cartagena — chapter 5, Nutrición, abonamiento y fertilización de la naranjilla; INIAP Manual Técnico 77, first edition 2010](https://repositorio.iniap.gob.ec/bitstreams/fdfc6fcb-7e28-4996-94d9-6b143adcec5c/download).
