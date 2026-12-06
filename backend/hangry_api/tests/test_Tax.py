import unittest

from api.controllers import Tax

class TaxTests(unittest.TestCase):
  def test_simple_tax_with_default_delivery_fee(self):
    subtotal = 15
    delivery_fee = 3.50
    self.assertEqual(Tax.calculate(subtotal, delivery_fee), 1.53)
