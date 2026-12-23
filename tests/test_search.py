import unittest

from calc.arrays import binary_search


class BinarySearchTests(unittest.TestCase):
    def test_found(self):
        values = [-5, 0, 3, 8, 20]
        for target in values:
            with self.subTest(target=target):
                index = binary_search(values, target)
                self.assertIsNotNone(index)
                self.assertEqual(values[index], target)

    def test_first_index_is_valid(self):
        self.assertEqual(binary_search([1, 2, 3], 1), 0)

    def test_duplicates(self):
        values = [1, 2, 2, 2, 3]
        index = binary_search(values, 2)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 2)

    def test_missing(self):
        self.assertIsNone(binary_search([1, 3, 5], 4))
        self.assertIsNone(binary_search([1, 3, 5], -10))
        self.assertIsNone(binary_search([1, 3, 5], 100))


if __name__ == "__main__":
    unittest.main()
