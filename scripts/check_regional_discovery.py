#!/usr/bin/env python3
"""Check regional-discovery crosswalk joins, never crop suitability or completeness."""
import argparse
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ['source_id', 'pdf_page', 'printed_page', 'source_taxon', 'target_id', 'mapping_status']
HTML_FIELDS = ['source_id', 'source_locator', 'source_label', 'target_id', 'mapping_status']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('crosswalk', type=Path)
    args = parser.parse_args()
    with (ROOT / 'docs/research/global-food/targets.csv').open(newline='') as handle:
        targets = {row['id']: row for row in csv.DictReader(handle)}
    with args.crosswalk.open(newline='') as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames not in (FIELDS, HTML_FIELDS):
            raise ValueError('Unexpected discovery columns')
        pdf = reader.fieldnames == FIELDS
        rows = list(reader)
    if not rows:
        raise ValueError('Empty discovery crosswalk')
    seen = set()
    for row in rows:
        if set(row) != set(FIELDS if pdf else HTML_FIELDS) or not all(
                isinstance(value, str) and value.strip() for value in row.values()):
            raise ValueError(f'Incomplete row: {row}')
        key = (row['source_id'], row['pdf_page'], row['source_taxon']) if pdf else (
            row['source_id'], row['source_locator'], row['source_label'])
        if key in seen:
            raise ValueError(f'Duplicate source entry: {key}')
        seen.add(key)
        for field in (('pdf_page', 'printed_page') if pdf else ()):
            if int(row[field]) < 1:
                raise ValueError(f'Invalid {field}: {key}')
        if row['target_id'] not in targets:
            raise ValueError(f'Unknown target: {row["target_id"]}')
        if row['mapping_status'] not in {'existing', 'new', 'purpose-review'}:
            raise ValueError(f'Unknown mapping status: {key}')
    counts = Counter(row['mapping_status'] for row in rows)
    print(f'PASS: {len(rows)} source-entry joins; ' + ', '.join(f'{n} {k}' for k, n in sorted(counts.items())) + '. Administrative checks only.')


if __name__ == '__main__':
    main()
