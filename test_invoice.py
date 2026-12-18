import unittest

from invoice import invoice_total


class InvoiceTest(unittest.TestCase):
    def test_no_discount(self):
        self.assertEqual(invoice_total([(10, 3)]), 30)

    def test_discount_applies_once_to_whole_invoice(self):
        # 10*2 + 20*1 = 40; 10% off -> 36
        self.assertEqual(invoice_total([(10, 2), (20, 1)], 10), 36)


if __name__ == "__main__":
    unittest.main()
