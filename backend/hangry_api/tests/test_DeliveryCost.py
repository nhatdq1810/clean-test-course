import unittest
from types import SimpleNamespace

from api.controllers import Delivery


class DeliveryCostTests(unittest.TestCase):
  def test_lots_of_items(self):
    order = [SimpleNamespace(quantity=5) for _ in range(3)]
    self.assertEqual(Delivery.calculate(order, 6), 7.50)

  def test_middle_of_the_road_items(self):
    order = [SimpleNamespace(quantity=2) for _ in range(3)]
    self.assertEqual(Delivery.calculate(order, 4), 5)

  def test_little_items_use_default_delivery_fee(self):
    order = [SimpleNamespace(quantity=3), SimpleNamespace(quantity=1)]
    self.assertEqual(Delivery.calculate(order, 2), 3.50)
