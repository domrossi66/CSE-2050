import unittest
from contains_permutation import contains_permutation
class Test(unittest.TestCase):

    def test_contains_permutation(self):
        """Tests if the contains_permutation function works as intended"""
        self.assertEqual(contains_permutation("keyboard", "boy"), True)
        

if __name__ == '__main__':
    unittest.main()