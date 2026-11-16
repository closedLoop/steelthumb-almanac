#!/usr/bin/env python3
"""Unit and smoke tests for scripts/build_web.py."""

import json
import re
import tempfile
import unittest
from pathlib import Path

from build_web import build_site


class BuildWebTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.bundle = root / "references"
        (self.bundle / "crops").mkdir(parents=True)
        (self.bundle / "procedures").mkdir(parents=True)
        (self.bundle / "sources" / "licenses").mkdir(parents=True)
        (self.bundle / "index.md").write_text("# Index\n\nSee [Blueberry](crops/blueberry.md).\n", encoding="utf-8")
        (self.bundle / "sources" / "licenses" / "NOTICE.txt").write_text("MIT license\n", encoding="utf-8")
        (self.bundle / "crops" / "blueberry.md").write_text(
            """---
type: Crop
title: Blueberry & Lion's Mane
description: 'Acid-soil blueberry & "quoted" text with apostrophe''s.'
status: draft
sources:
- id: rhs
  title: RHS Blueberries
  resource: https://www.rhs.org.uk/fruit/blueberries/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: acid-ph
    kind: recommendation
    statement: Target soil pH 4.5 to 5.5.
    quantity:
      property: soil_ph
      min: 4.5
      max: 5.5
      unit: pH
    evidence:
    - source_id: rhs
      relation: supports
      locator: Quick facts
---

# Blueberry

<a id="acid-ph"></a>
Target soil pH 4.5 to 5.5.[^rhs]

| Decision | Value |
| --- | --- |
| Plant | [Establish blueberry](../procedures/establish-blueberry.md#prep) |
| License | [Notice](../sources/licenses/NOTICE.txt) |

[^rhs]: RHS Blueberries.
""",
            encoding="utf-8",
        )
        (self.bundle / "procedures" / "establish-blueberry.md").write_text(
            """---
type: Procedure
title: Establish blueberry
description: Prepare acidic bed.
status: draft
sources: []
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims: []
  relations:
  - predicate: applies_to
    target: /crops/blueberry.md
---

# Establish blueberry

Use [blueberry](../crops/blueberry.md).

<a id="prep"></a>
Prepare pH 5.0 bed.
""",
            encoding="utf-8",
        )
        self.targets = root / "targets.csv"
        self.targets.write_text(
            "id,name,category,discovery_basis,status,profile,route_review,next_action,global_coverage\n"
            "blueberry,Blueberry,fruit-and-nut,editorial,scoped-draft,skills/steelthumb-almanac/references/crops/blueberry.md,docs/review.md,Expand,unassessed\n",
            encoding="utf-8",
        )
        self.out = root / "out" / "almanac"

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_build_site_outputs_seo_links_raw_and_agents(self) -> None:
        summary = build_site(
            bundle_root=self.bundle,
            targets_csv=self.targets,
            out_dir=self.out,
            site_url="https://steelthumb.com",
            base_path="/almanac",
            git_sha="abc123def456",
        )
        self.assertEqual(summary["concepts"], 2)
        self.assertEqual(summary["claims"], 1)
        self.assertTrue((self.out / "index.html").is_file())
        self.assertTrue((self.out / "crops" / "blueberry" / "index.html").is_file())
        self.assertTrue((self.out / "raw" / "crops" / "blueberry.md").is_file())
        self.assertTrue((self.out / "llms.txt").is_file())

        blueberry_html = (self.out / "crops" / "blueberry" / "index.html").read_text(encoding="utf-8")
        # Link rewriting
        self.assertIn('href="/almanac/procedures/establish-blueberry/#prep"', blueberry_html)
        self.assertIn('href="/almanac/raw/sources/licenses/NOTICE.txt"', blueberry_html)
        self.assertIn('class="table-wrapper"', blueberry_html)
        # Backlinks from procedure applying_to blueberry
        self.assertIn('Connected concepts (1)', blueberry_html)
        self.assertIn('Establish blueberry', blueberry_html)
        # SEO audit invariants: canonical, title len, description len, og match
        title = re.search(r"<title>([^<]+)</title>", blueberry_html).group(1)
        og_title = re.search(r'property="og:title" content="([^"]+)"', blueberry_html).group(1)
        desc = re.search(r'name="description" content="([^"]+)"', blueberry_html).group(1)
        og_desc = re.search(r'property="og:description" content="([^"]+)"', blueberry_html).group(1)
        canonical = re.search(r'rel="canonical" href="([^"]+)"', blueberry_html).group(1)
        self.assertEqual(title, og_title)
        self.assertEqual(desc, og_desc)
        self.assertEqual(canonical, "https://steelthumb.com/almanac/crops/blueberry/")
        self.assertTrue(10 <= len(title) <= 90)
        self.assertTrue(50 <= len(desc) <= 320)

        manifest = json.loads((self.out / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["gitSha"], "abc123def456")
        routes = json.loads((self.out / "routes.json").read_text(encoding="utf-8"))
        self.assertIn("/almanac/crops/blueberry/", routes)


if __name__ == "__main__":
    unittest.main()
