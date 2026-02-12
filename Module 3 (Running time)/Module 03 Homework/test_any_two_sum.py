import unittest
from any_two_sum import any_two_sum

class Test(unittest.TestCase):

    def test_any_two_sum(self):
        """Tests if any_two_sum works as intended"""
        numbers = [1,3,4,5]
        sum = 7
        self.assertEqual(any_two_sum(numbers, sum), True)
        


if __name__ == '__main__':
    unittest.main()