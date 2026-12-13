import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]


class QuickstartTests(unittest.TestCase):
    def test_documented_turkish_timing_example(self):
        result = subprocess.run(
            [sys.executable, "-X", "utf8", "skills/ig-reel/beats.py",
             "examples/tr/teklif-reels.txt", "--lang", "tr",
             "--target", "30", "--wpm", "150", "--json"],
            cwd=ROOT, check=True, capture_output=True, encoding="utf-8",
        )
        report = json.loads(result.stdout)
        self.assertEqual(report["total_words"], 46)
        self.assertAlmostEqual(report["total_seconds"], 18.4)
        self.assertTrue(report["beats"][0]["text"].endswith("?"))
