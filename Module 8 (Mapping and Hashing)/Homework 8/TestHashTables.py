import unittest
import random
random.seed(658) 

from SeparateChainingHashTable import SeparateChainingHashTable
from LinearProbingHashTable import LinearProbingHashTable

class TestHashTableFactory:

    def test_put_get_sequential(self):
        """Tests setting and retrieving key-value pairs sequentially."""
        table = SeparateChainingHashTable()  # Replace with the desired hash table class
        num_items = 100
        keys = [f'key{i}' for i in range(num_items)]
        values = [random.randint(1, 1000) for _ in range(num_items)]
        for key, value in zip(keys, values):
            table[key] = value
        for key, value in zip(keys, values):
            self.assertEqual(table[key], value)

    def test_put_get_remove_sequential(self):
        """Tests setting, retrieving, and removing key-value pairs sequentially."""
        table = SeparateChainingHashTable()  # Replace with the desired hash table class
        num_items = 100
        keys = [f'key{i}' for i in range(num_items)]
        values = [random.randint(1, 1000) for _ in range(num_items)]
        # Add items sequentially
        for key, value in zip(keys, values):
            table[key] = value
        # Remove half the items sequentially
        for key in keys[:num_items // 2]:
            del table[key]
        # Test remaining items
        for key, value in zip(keys[num_items // 2:], values[num_items // 2:]):
            self.assertEqual(table[key], value)

class TestSeparateChainingHashTable(unittest.TestCase):

    def test_init(self):
        """Tests initialization with default parameters."""
        table = SeparateChainingHashTable()
        self.assertEqual(len(table._n_buckets), 2)  # Default number of buckets

    def test_get_loadfactor(self):
        """Tests calculating the current load factor."""
        table = SeparateChainingHashTable()
        for i in range(5):
            table[f'item{i}'] = i
        self.assertAlmostEqual(table.get_loadfactor(), 2.5)  # Assuming 2 buckets

        improper_table = SeparateChainingHashTable()
        for i in range(10):
            table[f'item{i}'] = i
        self.assertEqual(table.get_loadfactor, ValueError)

    # Add more tests here for SeparateChainingHashTable
    def test_resize_buckets(self):
        """Tests automatic resizing of buckets when load factor increases."""
        # Implement resizing logic in SeparateChainingHashTable first
        table = SeparateChainingHashTable()
        initial_buckets = len(table._n_buckets)
        for i in range(initial_buckets * 2):  # Trigger resize
            table[f'key{i}'] = i
        self.assertGreater(len(table._n_buckets), initial_buckets)

    def test_put_get_random(self):
        """Tests setting and retrieving random key-value pairs."""
        table = SeparateChainingHashTable()
        num_items = 100
        keys = [f'key{i}' for i in range(num_items)]
        values = [random.randint(1, 1000) for _ in range(num_items)]
        for key, value in zip(keys, values):
            table[key] = value
        for key, value in zip(keys, values):
            self.assertEqual(table[key], value)


class TestLinearProbingHashTable(unittest.TestCase):

    def test_init(self):
        """Tests initialization with default parameters."""
        table = LinearProbingHashTable()
        self.assertEqual(len(table._n_buckets), 2)  # Default number of buckets

    def test_get_loadfactor(self):
        """Tests calculating the current load factor."""
        table = LinearProbingHashTable()
        for i in range(5):
            table[f'item{i}'] = i
        self.assertAlmostEqual(table.get_loadfactor(), 2.5)  # Assuming 2 buckets

if __name__ == '__main__':
    unittest.main()