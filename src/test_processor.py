import unittest
from processor import OrderProcessor

class TestOrderProcessor(unittest.TestCase):
    def setUp(self):
        self.processor = OrderProcessor(tax_rate=0.15)

    def test_calculation_with_mixed_types(self):
        # Simula uma entrada comum de formulários web (strings)
        items = [
            {"price": 100},
            {"price": 50.0},
            {"price": "25"} 
        ]
        # Esperado: (100 + 50 + 25) * 1.15 = 201.25
        result = self.processor.calculate_total(items)
        self.assertEqual(result, 201.25)

if __name__ == "__main__":
    unittest.main()