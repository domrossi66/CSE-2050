import unittest
import random
from linked_list import LinkedList

class IterLL(LinkedList):
    def __iter__(self):
        node = self._head
        while node is not None:
            yield node
            node = node.link

    def items(self):
        return [node.data for node in self]

class TestLinkedList(unittest.TestCase):
    def setUp(self):
        self.LL = LinkedList()

    def test_add_last_single_item(self):
        LL = IterLL()
        LL.add_last(9)
        self.assertEqual([9], LL.items())

    def test_add_last_many_items(self):
        LL = IterLL()
        items = list(range(10))
        for i in items:
            LL.add_last(i)
        self.assertEqual(items, LL.items())

    def test_sum_all_random(self):
        for _ in range(10):
            items = [random.randint(-100, 100) for i in range(100)]
            LL = IterLL(items)
            self.assertEqual(sum(items), LL.sum_all())

    def test_contains_random(self):
        for _ in range(10):
            items = [random.randint(-100, 100) for i in range(100)]
            LL = IterLL(items)
            for i in items:
                self.assertIn(i, LL.items())
            for i in range(-200, -101):
                self.assertNotIn(i, LL.items())
            for i in range(101, 200):
                self.assertNotIn(i, LL.items())

    def test_remove_all(self):
        items_orig = list(range(10))
        for i in items_orig:
            items = items_orig[:]
            LL = IterLL(items)
            LL.remove_all(i)
            while i in items:
                items.remove(i)
            self.assertEqual(items, LL.items())

    def test_remove_all_random(self):
        for _ in range(10):
            items_orig = [random.randint(-100, 100) for i in range(100)]
            for i in items_orig:
                items = items_orig[:]
                LL = IterLL(items)
                LL.remove_all(i)
                while i in items:
                    items.remove(i)
                self.assertEqual(items, LL.items())

    def test_reverse_small(self):
        items = list(range(10))
        LL = IterLL(items)
        LL.reverse()
        items.reverse()
        self.assertEqual(items, LL.items())

    def test_reverse_random(self):
        for _ in range(10):
            items = [random.randint(-100, 100) for i in range(100)]
            LL = IterLL(items)
            LL.reverse()
            items.reverse()
            self.assertEqual(items, LL.items())


if __name__ == "__main__":
    unittest.main(verbosity=2)
