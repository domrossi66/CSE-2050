from DoublyLinkedList import Node
from DoublyLinkedList import DoublyLinkedList as DLL

import unittest
import random


class TestNode(unittest.TestCase):
    def test_init(self):
        n1 = Node(5)
        self.assertEqual(n1.data, 5)
        self.assertEqual(n1.link, None)
        self.assertEqual(n1.prev, None)

    def test_linking(self):
        n1 = Node(5)
        n2 = Node(6, prev=n1)
        # n1.link = n2
        self.assertEqual(n2.prev, n1)
        self.assertIsNone(n2.link)
        self.assertEqual(n1.link, n2)

class TestDLL(unittest.TestCase):
    def test_add_last(self):
        n = 10
        dLL1 = DLL(range(n))

        self.assertEqual(len(dLL1), n)
        self.assertEqual(dLL1.get_head(), 0)
        self.assertEqual(dLL1.get_tail(), n-1)

    

unittest.main()