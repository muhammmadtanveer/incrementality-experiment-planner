import unittest

from app import analyze, sample_size


class SampleSizeTests(unittest.TestCase):
    def test_known_planning_value(self):
        self.assertEqual(sample_size(0.05, 0.01), 7664)

    def test_stricter_alpha_needs_more_visitors(self):
        self.assertGreater(
            sample_size(0.05, 0.01, alpha=0.01),
            sample_size(0.05, 0.01, alpha=0.05),
        )

    def test_invalid_alpha_and_power_raise_value_error(self):
        for kwargs in ({"alpha": 0}, {"alpha": 1}, {"power": 0}, {"power": 1}):
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(ValueError):
                    sample_size(0.05, 0.01, **kwargs)


class AnalyzeTests(unittest.TestCase):
    def test_sample_holdout_result(self):
        result = analyze(260, 5200, 332, 5200)
        self.assertEqual(result["control_rate"], 0.05)
        self.assertEqual(result["relative_lift"], 0.2769)
        self.assertEqual(result["decision"], "significant")

    def test_zero_visitors_raise_value_error(self):
        with self.assertRaises(ValueError):
            analyze(5, 0, 5, 100)

    def test_conversions_above_visitors_raise_value_error(self):
        with self.assertRaises(ValueError):
            analyze(150, 100, 5, 100)


if __name__ == "__main__":
    unittest.main()
