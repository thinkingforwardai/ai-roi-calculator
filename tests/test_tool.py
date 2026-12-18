import json
import unittest

from tool import assess, read


class ToolTest(unittest.TestCase):
    def test_examples_and_edge_cases(self):
        data = read('example.json')
        report = json.loads(assess(data)[0])
        self.assertEqual(report['roi_percent'], '20.00')
        self.assertEqual(report['payback_months'], '9.00')
        self.assertEqual(report['break_even_monthly_benefit'], '12500.00')
        data['monthly_benefit'] = '12000'
        self.assertEqual(json.loads(assess(data)[0])['roi_percent'], '-4.00')
        data.update(upfront='0', monthly_cost='0', monthly_benefit='0')
        empty = json.loads(assess(data)[0])
        self.assertIsNone(empty['roi_percent'])
        self.assertIsNone(empty['payback_months'])
        for bad in ['NaN', '-1', 1.1, '1e50000']:
            data['monthly_cost'] = bad
            with self.assertRaises(ValueError):
                assess(data)
