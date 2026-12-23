import unittest

from src.decision_stump import predict,calculate_accuracy

class TestDecisionStump(unittest.TestCase):

    def test_greater_high(self):
        # Test that a value greater than the threshold predicts "high"
        self.assertEqual(predict("90", "80", "greater"), "High")

    def test_greater_low(self):
        # Test that a value less than or equal to the threshold predicts "low"
        self.assertEqual(predict("60", "80", "greater"), "Low")

    def test_less_high(self):
        # Test that a value less than the threshold predicts "high"
        self.assertEqual(predict("20", "30", "less"), "High")

    def test_less_low(self):
        # Test that a value greater than or equal to the threshold predicts "low"
        self.assertEqual(predict("50", "30", "less"), "Low")

    def test_accuracy(self):
        # Test that the accuracy is calculated correctly
        actual = ["High", "Low", "High", "Low"]
        predicted = ["High", "Low", "Low", "Low"]

        self.assertEqual(calculate_accuracy(actual, predicted), 75.0)

    def test_accuracy_empty(self):
        # Test that the accuracy is 0 when there are no actual values
        self.assertEqual(calculate_accuracy([], []), 0)

if __name__ == '__main__':
    unittest.main()