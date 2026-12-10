import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from main import run

class ProjectTests(unittest.TestCase):
    def test_case_01(self):
        actual=run({'class_counts': [{'label': 'a', 'count': 90}, {'label': 'b', 'count': 10}]})
        for key,value in {'imbalance_ratio': 9, 'minority_classes': ['b'], 'fractions': {'a': 0.9, 'b': 0.1}}.items():
            self.assertEqual(actual[key],value)
    def test_case_02(self):
        actual=run({'class_counts': [{'label': 'a', 'count': 5}, {'label': 'b', 'count': 5}]})
        for key,value in {'minority_classes': ['a', 'b'], 'imbalance_ratio': 1}.items():
            self.assertEqual(actual[key],value)
    def test_case_03(self):
        actual=run({'class_counts': [{'label': 'a', 'count': 10}, {'label': 'b', 'count': 0}]})
        for key,value in {'zero_support': ['b'], 'imbalance_ratio': None}.items():
            self.assertEqual(actual[key],value)
    def test_case_04(self):
        actual=run({'class_counts': []})
        for key,value in {'total': 0, 'classes': 0}.items():
            self.assertEqual(actual[key],value)
    def test_case_05(self):
        actual=run({'class_counts': [{'label': 'a', 'count': 0}]})
        for key,value in {'fractions': {'a': None}}.items():
            self.assertEqual(actual[key],value)
    def test_case_06(self):
        with self.assertRaises(ValueError):
            run({'class_counts': [{'label': 'a', 'count': 1}, {'label': 'a', 'count': 2}]})
    def test_case_07(self):
        with self.assertRaises(ValueError):
            run({'class_counts': [{'label': 'a', 'count': -1}]})
    def test_cli_example(self):
        result=subprocess.run([sys.executable,'main.py','examples/input.json'],capture_output=True,text=True,timeout=15)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(json.loads(result.stdout),json.loads(Path('examples/output.json').read_text()))

    def test_cli_invalid_json(self):
        with tempfile.TemporaryDirectory() as d:
            bad=Path(d)/'invalid.json'; bad.write_text('{')
            result=subprocess.run([sys.executable,'main.py',str(bad)],capture_output=True,text=True,timeout=15)
            self.assertEqual(result.returncode,2)
            self.assertIn('Invalid input',result.stderr)
