import unittest
import random
from magicsort2 import MagicCase
from magicsort2 import INVERSION_BOUND
from magicsort2 import linear_scan, reverse_list, magic_insertionsort, magic_mergesort, magic_quicksort, magicsort, merge

# write your unit tests below
class TestLinearScan(unittest.TestCase):
    def test_sorted(self):
        """test if returns correct MagicCase when list already sorted."""
        L = [1,2,3,4,5]
        self.assertEqual(linear_scan(L), MagicCase.SORTED)

    def test_constant_num_inversions(self):
        """test if returns correct MagicCase when fewer than INVERSION_BOUND adjacent elements inverted."""
        L = [5,3,4,1,2]
        self.assertEqual(linear_scan(L), MagicCase.CONSTANT_NUM_INVERSIONS)

    def test_reversed(self):
        """test if returns correct MagicCase when list reverse sorted."""
        L = [5,4,3,2,1]
        self.assertEqual(linear_scan(L), MagicCase.REVERSE_SORTED)

    def test_general(self):
        """test if returns correct MagicCase when no special cases apply."""
        L = [14,13,12,10,11,9,8,7,15,5,6,4,3,1,2,0,]
        self.assertEqual(linear_scan(L), MagicCase.GENERAL)

class TestReverseList(unittest.TestCase):
    def test_reverse_list(self):
        """tests variety of lists."""
        A = [5,4,3,2,1] #reverse sorted
        B = [1,2,3,4,5] #sorted
        C = [1,3,5,7,9] #random
        self.assertEqual(reverse_list(A), [1,2,3,4,5])
        self.assertEqual(reverse_list(B), [5,4,3,2,1])
        self.assertEqual(reverse_list(C), [9,7,5,3,1])

    def test_empty_list(self):
        """tests empty list."""
        L = []
        self.assertEqual(reverse_list(L), [])

    def test_single_list(self):
        """tests list with single element."""
        L = [1]
        self.assertEqual(reverse_list(L), [1])

class TestMagicInsertionSort(unittest.TestCase):
    def test_magic_insertionsort(self):
        """test variety of lists"""
        A = [5,4,3,2,1] #reverse sorted
        B = [1,2,3,4,5] #sorted
        C = [2,5,3,7,8,6,4,0] #random
        self.assertEqual(magic_insertionsort(A, left=1, right=3), [5,2,3,4,1])
        self.assertEqual(magic_insertionsort(B, left=1, right=3), [1,2,3,4,5])
        self.assertEqual(magic_insertionsort(C, left=1, right=5), [2,3,5,6,7,8,4,0])

    def test_empty_list(self):
        """tests empty list."""
        L = []
        self.assertEqual(magic_insertionsort(L,0,0), [])

    def test_single_list(self):
        """tests list with single element."""
        L = [1]
        self.assertEqual(magic_insertionsort(L,0,0), [1])


class TestMagicMergeSort(unittest.TestCase):
    def test_magic_mergesort(self):
        """tests variety of lists."""
        #sorted
        L = [1, 2, 3, 4, 5]
        magic_mergesort(L, 0, len(L) - 1)
        self.assertEqual(L, [1, 2, 3, 4, 5]) 
        
        #reverse sorted
        L = [5, 4, 3, 2, 1]
        magic_mergesort(L, 0, len(L) - 1)
        self.assertEqual(L, [1, 2, 3, 4, 5]) 

        #random
        L = [random.randint(1, 100) for _ in range(20)]
        sorted_L = sorted(L)
        magic_mergesort(L, 0, len(L) - 1)
        self.assertEqual(L, sorted_L)

    def test_empty_list(self):
        """test empty list."""
        L = []
        magic_mergesort(L, 0, len(L) - 1)
        self.assertEqual(L, [])

    def test_single_list(self):
        """tests list with single element."""
        L = [1]
        magic_mergesort(L, 0, len(L) - 1)
        self.assertEqual(L, [1])


class TestMagicQuickSort(unittest.TestCase):
    def test_magic_quicksort(self):
        """tests variety of lists."""
        #sorted
        L = [1, 2, 3, 4, 5]
        magic_quicksort(L, 0, len(L) - 1)
        self.assertEqual(L, [1, 2, 3, 4, 5])
        
        #reverse sorted
        L = [5, 4, 3, 2, 1]
        magic_quicksort(L, 0, len(L) - 1)
        self.assertEqual(L, [1, 2, 3, 4, 5])

        #random
        L = [random.randint(1, 100) for _ in range(20)]
        sorted_L = sorted(L)
        magic_quicksort(L, 0, len(L) - 1)
        self.assertEqual(L, sorted_L)

    def test_empty_list(self):
        """test empty list."""
        L = []
        magic_quicksort(L, 0, len(L) - 1)
        self.assertEqual(L, [])

    def test_single_list(self):
        """tests list with single element."""
        L = [1]
        magic_quicksort(L, 0, len(L) - 1)
        self.assertEqual(L, [1])

class TestMagicSort(unittest.TestCase):
    def test_sorted_list(self):
        """test already sorted list."""
        L = [1, 2, 3, 4, 5]
        sorted_L = magicsort(L)
        self.assertEqual(sorted_L, [1, 2, 3, 4, 5])

    def test_reverse_sorted_list(self):
        """test reverse sorted list."""
        L = [5, 4, 3, 2, 1]
        sorted_L = magicsort(L)
        self.assertEqual(sorted_L, ([1, 2, 3, 4, 5], set()))

    def test_constant_num_inversions(self):
        """test constant number of inversions."""
        L = [3, 2, 4, 1, 5, 6, 9, 8, 10, 7]
        sorted_L = magicsort(L)
        self.assertEqual(sorted_L, ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], set()))

    def test_general_case(self):
        """test general case list."""
        L = [14, 13, 4, 10, 11, 0, 8, 7, 16, 5, 6, 12, 3, 1, 15, 2, 9]
        sorted_L = magicsort(L)
        self.assertEqual(sorted_L, (list(range(17)), set()))

if __name__ == "__main__":
    unittest.main()