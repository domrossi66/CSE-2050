import unittest
import random
from hw6 import bubble_sort, selection_sort, insertion_sort

class SortingTestFactory:
    """This class provides methods to generate test cases for sorting algorithms."""
    def setUp(self, sorting_alg):
        """
        Set up the sorting algorithm for testing.
        Args:
            sorting_alg (function): The sorting algorithm to be tested.
        """
        self.sorting_alg = sorting_alg

    #####################################################################################
    ################## implement the common test scenarios  #############################
    ############## empty list, sorted list, reverse sorted list, random list ############
    #####################################################################################
        
    def assert_sorts(self, L):
        L_expected = sorted(L[:])
        self.sorting_alg(L)
        self.assertEqual(L, L_expected)
        
    def test_empty(self):
        """Tests the sorting algorithm on an empty list"""
        L = []
        self.assert_sorts(L)

    def test_sorted(self):
        """Tests the sorting algorithm on a sorted list"""
        n = 10
        L = [i for i in range(n)]
        self.assert_sorts(L)

    def test_reverse_sorted(self):
        """Tests the sorting algorithm on a list sorted in reverse order"""
        n = 10
        L = [n-1 for i in range(n)]
        self.assert_sorts(L)

    def test_random(self):
        """Tests the sorting algorithm on a list with random elements"""
        n = 10
        L = [random.randint(0,n) for i in range(n)]
        self.assert_sorts(L)
        


class TestBubble(SortingTestFactory, unittest.TestCase):
    """Test class for the bubble sort algorithm."""
    def setUp(self):
        """Set up the bubble sort algorithm for testing."""
        return super().setUp(bubble_sort)
        

class TestInsertion(SortingTestFactory, unittest.TestCase):
    """Test class for the insertion sort algorithm."""
    def setUp(self):
        """Set up the insertion sort algorthim for testing"""
        return super().setUp(insertion_sort)

class TestSelection(SortingTestFactory, unittest.TestCase):
    """Test class for the selection sort algorithm."""
    def setUp(self):
        """Set up the selection sort algorithm for testing"""
        return super().setUp(selection_sort)

if __name__ == "__main__":
    unittest.main()
