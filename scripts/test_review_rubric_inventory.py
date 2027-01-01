"""Guard against turning score notation into an unsupported quality verdict."""
import csv
import tempfile
import unittest
from unittest import mock
import review_rubric_inventory as module
from pathlib import Path

from review_rubric_inventory import ORDER, RUBRIC, WORK, inventory, render, scan_text


class NotationTests(unittest.TestCase):
    def scan(self, text):
        return scan_text(ORDER + '\n' + text)

    def test_raw_arithmetic(self):
        records, findings = self.scan('3/4/4/4/3/3/3/4/4/4 = 88.75/100')
        self.assertEqual(findings, [])
        self.assertEqual(records[0]['calculated_total'], '88.75')
        self.assertEqual(self.scan('3/4/4/4/3/3/3/4/4/4 = 99')[1][0]['kind'], 'arithmetic')

    def test_weighted_points_are_not_raw_rating_failures(self):
        records, findings = self.scan('9/9/14/5/9/14/9/5/10/9 = 93')
        self.assertEqual([f['kind'] for f in findings], ['weighted-or-other'])
        self.assertNotIn('calculated_total', records[0])

    def test_weights_before_or_after_are_not_scores(self):
        for text in ['weights: `10/10/15/5/10/15/10/5/10/10`',
                     'the existing 10/10/15/5/10/15/10/5/10/10 weights.']:
            records, findings = self.scan(text)
            self.assertEqual(records[0]['kind'], 'weight-declaration')
            self.assertEqual([f['kind'] for f in findings], ['no-tuple'])
        records, _ = self.scan('Rating: 10/10/15/5/10/15/10/5/10/10')
        self.assertEqual(records[0]['kind'], 'weighted-or-other')

    def test_nr_is_not_zero_and_no_total_computed(self):
        records, findings = self.scan('NR/4/4/4/3/3/3/4/4/4 = 88.75')
        self.assertEqual(findings, [])
        self.assertEqual(records[0]['kind'], 'partial-raw')
        self.assertNotIn('calculated_total', records[0])

    def test_explicit_scale_and_out_of_range(self):
        _, findings = self.scan('scale `0-5`\n5/13/10/10/9/9/9/10/10/10')
        self.assertEqual([f['kind'] for f in findings], ['declared-0-5', 'outside-both-ranges'])
        self.assertEqual(self.scan('-1/4/4/4/3/3/3/4/4/4')[1][0]['kind'], 'outside-both-ranges')

    def test_precision_half_points_and_order(self):
        self.assertEqual(self.scan('3.5/4/4/4/3/3/3/4/4/4')[1], [])
        self.assertEqual(self.scan('3.25/4/4/4/3/3/3/4/4/4')[1][0]['kind'], 'non-half-step')
        records, findings = scan_text('3/4/4/4/3/3/3/4/4/4 = 99')
        self.assertEqual(findings, [])
        self.assertNotIn('calculated_total', records[0])

    def test_examples_quotes_dates_and_long_vectors_do_not_become_scores(self):
        text = '```text\n5/5/5/5/5/5/5/5/5/5\n```\n> 5/5/5/5/5/5/5/5/5/5\n2026/12/31\n4/4/4/4/4/4/4/4/4/4/4'
        self.assertEqual(self.scan(text)[0], [])
        self.assertEqual(self.scan(text)[1][0]['kind'], 'no-tuple')

    def test_example_order_does_not_license_total_check(self):
        records, findings = scan_text('```\n' + ORDER + '\n```\n3/4/4/4/3/3/3/4/4/4 = 99')
        self.assertEqual(findings, [])
        self.assertNotIn('calculated_total', records[0])

    def test_markdown_table_ratings_are_parsed_but_table_totals_not_claimed(self):
        records, findings = self.scan('| Crop | 3/4/4/4/3/3/3/4/4/4 | 99 |')
        self.assertEqual(findings, [])
        self.assertNotIn('calculated_total', records[0])


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / WORK).mkdir(parents=True)
        (self.root / RUBRIC).parent.mkdir(parents=True)
        (self.root / RUBRIC).write_text('0–4 anchored rubric')
        self.review = str(WORK / 'crop-review.md')
        (self.root / self.review).write_text(ORDER + '\n5/5/5/5/5/5/5/5/5/5')
        self.rows = [('leaves', self.review), ('seeds', self.review), ('umbrella', '')]

    def save(self):
        with (self.root / WORK / 'targets.csv').open('w', newline='') as f:
            w = csv.writer(f); w.writerow(['id', 'route_review']); w.writerows(self.rows)

    def test_shared_review_and_link_gap_are_not_duplicate_reviews(self):
        self.save(); data = inventory(self.root)
        self.assertEqual(len(data['reviews']), 1)
        self.assertEqual(data['reviews'][0]['target_ids'], ['leaves', 'seeds'])
        self.assertEqual(data['unlinked_target_ids'], ['umbrella'])
        self.assertIn('not a list of failed crops', render(data))

    def test_snapshots_change_and_replaced_review_leaves_scope(self):
        self.save(); first = inventory(self.root)
        (self.root / self.review).write_text(ORDER + '\n3/4/4/4/3/3/3/4/4/4')
        second = inventory(self.root)
        self.assertNotEqual(first['reviews'][0]['sha256'], second['reviews'][0]['sha256'])
        self.rows = [('leaves', '')]; self.save()
        self.assertEqual(inventory(self.root)['reviews'], [])

    def test_cli_detects_stale_generated_output(self):
        self.save()
        with mock.patch.object(module, 'ROOT', self.root):
            with mock.patch('sys.argv', ['inventory', '--write']), mock.patch('builtins.print'):
                module.main()
            with mock.patch('sys.argv', ['inventory']), mock.patch('builtins.print'):
                module.main()
                (self.root / self.review).write_text('Changed review')
                with self.assertRaisesRegex(SystemExit, 'STALE'):
                    module.main()

    def test_invalid_paths_and_duplicate_ids_rejected(self):
        for rows in [[('x', '../../outside')], [('x', '/tmp/outside')],
                     [('x', self.review), ('x', self.review)], [('x', str(WORK / 'missing.md'))]]:
            with self.subTest(rows=rows):
                self.rows = rows; self.save()
                with self.assertRaises(ValueError): inventory(self.root)


if __name__ == '__main__':
    unittest.main()
