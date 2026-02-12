import unittest
from bin_search import bin_search, bin_search_fast

class TestSearchFactory():
    """Provides some common tests for search functions"""
    def setUp(self, search_alg):
        self.search_alg = search_alg

    def test_empty(self):
        """Tests on an empty list"""
        L = []
        self.assertFalse(bin_search(0, L))

    def test_one(self):
        """Tests on a list with 1 item"""
        L = [0]
        self.assertFalse(bin_search(L, -1)) # False - smaller than first
        self.assertTrue(bin_search(L, 0))   # True
        self.assertFalse(bin_search(L, 1))  # False - larger than last

    def test_many(self):
        """Tests on lists with 0-100 items"""
        n = 100
        for size in range(n):
            # Create a list with this many items
            L = [i for i in range(size)]

            # Assert false for an item smaller than the first
            self.assertFalse(bin_search(L, -1))

            # Assert True for every item in the list
            # Assert False for every "in between" item
            for i in range(size):
                self.assertTrue(bin_search(L, i))
                self.assertFalse(bin_search(L, i+0.1))

            # Assert False for an item bigger than the last item
            self.assertFalse(bin_search(L, size))

class TestBinSearch(TestSearchFactory, unittest.TestCase):
    def setUp(self):
        return super().setUp(bin_search)

if __name__ == '__main__':
    unittest.main()