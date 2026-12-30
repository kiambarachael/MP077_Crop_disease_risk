import unittest

from src.processing_data import validate_data

class TestDataProcessing(unittest.TestCase):

    def setUp(self):
        # This sample data is used for testing purposes
        self.valid_data = [{"humidity": "65", "temperature": "25", "rainfall" : "20", "risk_level" : "Low"}]

    def test_valid_data(self):
        # it tests that valid data passes validation
        self.assertTrue(validate_data(self.valid_data))

    def test_empty_data(self):
        # it tests that empty data fails validation
        self.assertFalse(validate_data([]))

    def test_invalid_humidity(self):
        # it tests that data with invalid humidity fails validation
        data = self.valid_data.copy()
        data[0] = data[0].copy()
        data[0]["humidity"] = "120"

        self.assertFalse(validate_data(data))

    def test_invalid_temperature(self):
        # it tests that data with invalid temperature fails validation
        data = self.valid_data.copy()
        data[0] = data[0].copy()
        data[0]["temperature"] = "45"

        self.assertFalse(validate_data(data))

    def test_invalid_rainfall(self):
        # it tests that data with invalid rainfall fails validation
        data = self.valid_data.copy()
        data[0] = data[0].copy()
        data[0]["rainfall"] = "-5"

        self.assertFalse(validate_data(data))

    def test_invalid_risk_level(self):
        # it tests that data with invalid risk level fails validation
        data = self.valid_data.copy()
        data[0] = data[0].copy()
        data[0]["risk_level"] = "Medium"

        self.assertFalse(validate_data(data))

if __name__ == '__main__':
    unittest.main()