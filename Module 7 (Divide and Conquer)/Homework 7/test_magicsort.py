import unittest
from magicsort import MagicCase
from magicsort import INVERSION_BOUND
from magicsort import linear_scan, reverse_list, magic_insertionsort, magic_mergesort, magic_quicksort

# write your unit tests below

class TestMagicSort(unittest.TestCase):
    
    def test_linear_scan(self):
        """Tests that a linear scan works as intended"""
        L1 = [1,2,3,4,5]    
        L2 = [5,4,3,2,1]
        L3 = [1,2,4,3,5]
        L4 = [7,20,25,6,10,13,8,22,18,5,19,4,12,17,1,11,2,14,23,3,16,24,9,21,15]

        self.assertEqual(linear_scan(L1), 1)    # Test to recognize a sorted list
        self.assertEqual(linear_scan(L2), 3)    # Test to recognize a reversed list
        self.assertEqual(linear_scan(L3), 2)    # Test to recognize a constant num inv list
        self.assertEqual(linear_scan(L4), 0)    # Test to recognize a general list


    def test_reverse_list(self):
        """Tests that reverse_list function works as intended"""
        L1 = [6,5,4,3,2,1]
        L2 = [5,4,3,2,1]
        L3 = [1]
        L4 = []

        self.assertEqual(reverse_list(L1), [1,2,3,4,5]) # Test proper reversal of even numbered list
        self.assertEqual(reverse_list(L2), [1,2,3,4,5]) # Test proper reversal of odd numbered list
        self.assertEqual(reverse_list(L3), [1])         # Test proper reversal of one element list
        self.assertEqual(reverse_list(L4), [])          # Test proper reversal of empty list


    def test_magic_insertionsort(self):
        """Tests that magic_insertionsort works as intended"""
        L1 = [6,5,4,3,2,1]
        L2 = [5,4,3,2,1]
        L3 = [1]
        L4 = []

        self.assertEqual(magic_insertionsort(L1), [1,2,3,4,5]) # Test proper sorting of even numbered list
        self.assertEqual(magic_insertionsort(L2), [1,2,3,4,5]) # Test proper sorting of odd numbered list
        self.assertEqual(magic_insertionsort(L3), [1])         # Test proper sorting of one element list
        self.assertEqual(magic_insertionsort(L4), [])          # Test proper sorting of empty list

    def test_magic_mergesort(self):
        """Tests that the magic_mergesort works as intended"""
        L1 = [6,5,4,3,2,1]
        L2 = [5,4,3,2,1]
        L3 = [1]
        L4 = []

        self.assertEqual(magic_mergesort(L1), [1,2,3,4,5]) # Test proper sorting of even numbered list
        self.assertEqual(magic_mergesort(L2), [1,2,3,4,5]) # Test proper sorting of odd numbered list
        self.assertEqual(magic_mergesort(L3), [1])         # Test proper sorting of one element list
        self.assertEqual(magic_mergesort(L4), [])          # Test proper sorting of empty list

    def test_magic_quicksort(self):
        """"Tests that the magic_quicksort works as intended"""
        L1 = [6,5,4,3,2,1]
        L2 = [5,4,3,2,1]
        L3 = [1]
        L4 = []

        self.assertEqual(magic_quicksort(L1), [1,2,3,4,5]) # Test proper sorting of even numbered list
        self.assertEqual(magic_quicksort(L2), [1,2,3,4,5]) # Test proper sorting of odd numbered list
        self.assertEqual(magic_quicksort(L3), [1])         # Test proper sorting of one element list
        self.assertEqual(magic_quicksort(L4), [])          # Test proper sorting of empty list

if __name__ == "__main__":
    unittest.main()