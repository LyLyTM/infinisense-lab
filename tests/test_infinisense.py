import unittest
from fractions import Fraction
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from infinisense_lab import *


class TestBudget(unittest.TestCase):
    def test_budget_tokens(self):
        self.assertEqual(evidence_budget_tokens(), 12288)

    def test_reserved_fraction(self):
        self.assertEqual(reserved_fraction(), Fraction(1, 6))

    def test_free_slots(self):
        self.assertEqual(free_slots(), 10)
        self.assertEqual(free_slots() * TOKENS_PER_IMAGE, 10240)

    def test_crop_share_toy(self):
        self.assertEqual(crop_budget_share(3), Fraction(1, 4))
        self.assertEqual(crop_budget_share(12), Fraction(1))


class TestBaselines(unittest.TestCase):
    def test_implied_em_baseline(self):
        self.assertEqual(implied_baseline(MEMEYE_EM, EM_GAIN), Fraction(815, 1000))

    def test_implied_judged_baseline(self):
        self.assertEqual(implied_baseline(MEMEYE_JUDGED, JUDGED_GAIN), Fraction(726, 1000))

    def test_em_error_cut(self):
        # 7.5 / 18.5 = 15/37
        self.assertEqual(error_cut(Fraction(815, 1000), MEMEYE_EM), Fraction(15, 37))

    def test_judged_error_cut(self):
        # 7.2 / 27.4 = 36/137
        self.assertEqual(error_cut(Fraction(726, 1000), MEMEYE_JUDGED), Fraction(36, 137))

    def test_metric_gaps(self):
        self.assertEqual(metric_gap(MEMEYE_EM, MEMEYE_JUDGED), Fraction(92, 1000))
        self.assertEqual(metric_gap(BACKBONE2_EM, BACKBONE2_JUDGED), Fraction(127, 1000))
        self.assertEqual(
            metric_gap(Fraction(815, 1000), Fraction(726, 1000)), Fraction(89, 1000))


class TestBackbone(unittest.TestCase):
    def test_backbone_deltas_opposite_signs(self):
        self.assertEqual(BACKBONE2_EM - MEMEYE_EM, Fraction(23, 1000))
        self.assertEqual(BACKBONE2_JUDGED - MEMEYE_JUDGED, Fraction(-12, 1000))

    def test_gallery_between(self):
        self.assertLess(MEMEYE_EM, MEM_GALLERY)
        self.assertLess(MEM_GALLERY, BACKBONE2_EM)


class TestRoundingAndWilson(unittest.TestCase):
    def test_gain_interval(self):
        lo, hi = rounded_difference_interval(Fraction(815, 10), Fraction(890, 10))
        self.assertEqual((lo, hi), (Fraction(74, 10), Fraction(76, 10)))

    def test_wilson_contains_point_and_shrinks(self):
        lo1, hi1 = wilson_interval(0.89, 200)
        lo2, hi2 = wilson_interval(0.89, 2000)
        self.assertLess(lo1, 0.89)
        self.assertGreater(hi1, 0.89)
        self.assertLess(hi2 - lo2, hi1 - lo1)


if __name__ == "__main__":
    unittest.main()
