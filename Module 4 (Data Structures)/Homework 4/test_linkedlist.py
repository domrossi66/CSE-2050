from linkedlist import Node
from linkedlist import LinkedList
import unittest

class TestNode(unittest.TestCase):

    def test_init(self):
        """Tests that a node is initialized correctly"""
        n1 = Node(5)
        self.assertEqual(n1.item, 5)
        self.assertEqual(n1.link, None)

    def test_repr(self):
        """Tests that string reprsentation is correct"""
        n1 = Node(5)
        self.assertEqual(repr(n1), "Node(5)")
    

class TestLinkedList(unittest.TestCase):

    def test_init(self):
        """Tests that a linked list is initialized correctly"""
        #testing an empty linked list
        LL1 = LinkedList()
        self.assertEqual(LL1._len, 0)
        self.assertEqual(LL1._head, None)
        self.assertEqual(LL1._tail, None)

        #testing a full linked list
        LL2 = LinkedList([1, 2, 3])
        self.assertEqual(LL2.__len__(), 3)
        self.assertEqual(LL2.get_head(), 1)
        self.assertEqual(LL2.get_tail(), 3)

    def test_add_last(self):
        """Tests if the add_last function works as intended"""
        LL2 = LinkedList()
        for i in range(5):
            LL2.add_last(i)
        self.assertEqual(LL2.__len__(), i + 1)
        self.assertEqual(LL2.get_head(), 0)
        self.assertEqual(LL2.get_tail(), 4)

    def test_remove_first(self):
        """Tests if the remove_first function works as intended"""
        LL1 = LinkedList([1, 2, 3])
        removed_item = LL1.remove_first()
        self.assertEqual(removed_item, 1)
        self.assertEqual(LL1.__len__(), 2)
        self.assertEqual(LL1.get_head(), 2)
        self.assertEqual(LL1.get_tail(), 3)

    def test_add_first(self):
        """Tests if add_first works as intended"""
        LL2 = LinkedList()
        for i in range(5):
            LL2.add_first(i)
        self.assertEqual(LL2.__len__(), i + 1)
        self.assertEqual(LL2.get_head(), 0)
        self.assertEqual(LL2.get_tail(), 4)

    def test_remove_last(self):
        """Tests if the remove_last function works as intended"""
        LL1 = LinkedList([1, 2, 3])
        removed_item = LL1.remove_last()
        self.assertEqual(removed_item, 3)
        self.assertEqual(LL1.__len__(), 2)
        self.assertEqual(LL1.get_head(), 1)
        self.assertEqual(LL1.get_tail(), 2)
    
unittest.main()