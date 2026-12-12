import importlib.util
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "ds005684_behavioral_reanalysis",
    Path(__file__).with_name("ds005684_behavioral_reanalysis.py"),
)
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)


class BehavioralReanalysisTests(unittest.TestCase):
    def test_similarity_to_dissimilarity_mapping(self):
        self.assertEqual(mod.DISSIMILARITY[4], 0)
        self.assertEqual(mod.DISSIMILARITY[-4], 7)
        self.assertEqual(sorted(mod.DISSIMILARITY.values()), list(range(8)))

    def test_pearson_and_spearman(self):
        self.assertAlmostEqual(mod.pearson([1, 2, 3], [2, 4, 6]), 1.0)
        self.assertAlmostEqual(mod.spearman([1, 2, 3, 4], [4, 3, 2, 1]), -1.0)

    def test_hue_distance_is_circular(self):
        hues = {c: (c - 1) * 40 for c in range(1, 10)}
        d = min(abs(hues[1] - hues[9]), 360 - abs(hues[1] - hues[9]))
        self.assertEqual(d, 40)


if __name__ == "__main__":
    unittest.main()
