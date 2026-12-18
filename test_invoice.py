import unittest

from invoice import invoice_total


class InvoiceTest(unittest.TestCase):
    def test_no_discount(self):
        self.assertEqual(invoice_total([(10, 3)]), 30)


if __name__ == "__main__":
    unittest.main()
