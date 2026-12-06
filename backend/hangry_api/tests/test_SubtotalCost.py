import unittest
from types import SimpleNamespace

from api.controllers import Subtotal

class SubtotalCostTests(unittest.TestCase):
  def test_simple_cost(self):
    order = [
      SimpleNamespace(quantity=5, item=SimpleNamespace(price=1.0))
      for _ in range(3)
    ]
    self.assertEqual(Subtotal.calculate(order), 15)

  def test_complex_cost(self):
    order = [
      SimpleNamespace(quantity=2, item=SimpleNamespace(price=3.5)),
      SimpleNamespace(quantity=1, item=SimpleNamespace(price=4.5)),
    ]
    self.assertEqual(Subtotal.calculate(order), 11.5)
