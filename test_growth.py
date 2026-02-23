import unittest
from growth import sorted_squared_growth

class TestSortedSquaredGrowth(unittest.TestCase):

    # Normal Cases
    def test_case_1(self):
        self.assertEqual(
            sorted_squared_growth([-5, -2, 0, 3, 10]),
            [0, 4, 9, 25, 100]
        )

    def test_case_2(self):
        self.assertEqual(
            sorted_squared_growth([-8, -3, 2, 4, 12]),
            [4, 9, 16, 64, 144]
        )

    def test_case_3(self):
        self.assertEqual(
            sorted_squared_growth([-4, -1, 0, 2, 5]),
            [0, 1, 4, 16, 25]
        )

    # Edge Cases
    def test_empty_array(self):
        self.assertEqual(
            sorted_squared_growth([]),
            []
        )

    def test_single_element(self):
        self.assertEqual(
            sorted_squared_growth([3]),
            [9]
        )

    def test_all_negative(self):
        self.assertEqual(
            sorted_squared_growth([-7, -3, -1]),
            [1, 9, 49]
        )

if __name__ == '__main__':
    unittest.main()