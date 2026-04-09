import unittest
from src.predict import predict

class TestModel(unittest.TestCase):

    def test_prediction_output(self):
        sample_input = [6,148,72,35,0,33.6,0.627,50]

        result = predict(sample_input)

        self.assertIn(result, [0, 1])

if __name__ == "__main__":
    unittest.main()