from linked_list import LLNode
from linked_list import LinkedList
import unittest


class TestNode(unittest.TestCase):
    
    def test_sum_all_empty_list(self):
        """Tests sum_all on an empty list."""
        linked_list = LinkedList()
        self.assertEqual(linked_list.sum_all(), 0)

    def test_sum_all_single_node(self):
        """Tests sum_all on a list with a single node."""
        linked_list = LinkedList([5])
        self.assertEqual(linked_list.sum_all(), 5)

    def test_sum_all_multiple_nodes(self):
        """Tests sum_all on a list with multiple nodes."""
        linked_list = LinkedList([2, 4, 6])
        self.assertEqual(linked_list.sum_all(), 12)

    # def test_contains_existing_item(self):
    #     """Tests contains on an existing item."""
    #     linked_list = LinkedList([1, 3, 5])
    #     self.assertTrue(linked_list.contains(3))

    # def test_contains_nonexistent_item(self):
    #     """Tests contains on a non-existent item."""
    #     linked_list = LinkedList([1, 3, 5])
    #     self.assertFalse(linked_list.contains(7))

    # def test_contains_empty_list(self):
    #     """Tests contains on an empty list."""
    #     linked_list = LinkedList()
    #     self.assertFalse(linked_list.contains(10))

    def test_remove_all_existing_item(self):
        """Tests remove_all on an existing item."""
        linked_list = LinkedList([2, 2, 1, 3, 2])
        linked_list.remove_all(2)
        self.assertEqual(linked_list, LinkedList([1, 3]))

    def test_remove_all_nonexistent_item(self):
        """Tests remove_all on a non-existent item."""
        linked_list = LinkedList([4, 5, 6])
        linked_list.remove_all(7)
        self.assertEqual(linked_list, LinkedList([4, 5, 6]))

    def test_remove_all_empty_list(self):
        """Tests remove_all on an empty list."""
        linked_list = LinkedList()
        linked_list.remove_all(1)
        self.assertEqual(linked_list, LinkedList())

    # def test_reverse_empty_list(self):
    #     """Tests reverse on an empty list."""
    #     linked_list = LinkedList()
    #     linked_list.reverse()
    #     self.assertEqual(linked_list, LinkedList())

    # def test_reverse_single_node(self):
    #     """Tests reverse on a list with a single node."""
    #     linked_list = LinkedList([5])
    #     linked_list.reverse()
    #     self.assertEqual(linked_list, LinkedList([5]))

    # def test_reverse_multiple_nodes(self):
    #     """Tests reverse on a list with multiple nodes."""
    #     linked_list = LinkedList([1, 2, 3])
    #     linked_list.reverse()
    #     self.assertEqual(linked_list, LinkedList([3, 2, 1]))

unittest.main()