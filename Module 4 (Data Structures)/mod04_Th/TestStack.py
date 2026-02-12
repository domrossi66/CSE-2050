import unittest
from Stack import Stack, ListStack2

class TestStack(./):
    def setUp(self):
        self.datastructure = Stack

    def test_init(self):
        """Tests that we correctly initialize a stack"""
        s = self.datastructure()
        # s = Stack([1,2,3,4]) # add some items to the stack?
        #self.assertIsNone(s.peek())
        self.assertEqual(len(s), 0)
        self.assertTrue(s.is_empty())

    def test_basic_pushpop(self):
        """Tests a few pushes, then pops"""
        s = self.datastructure()
        n = 10 # when I am "spinning up" this code
        # n = 100
        # n = 1000 # change n to this once things seem to work

        for i in range(n):
            self.assertEqual(len(s), i)
            s.push(i)
            self.assertFalse(s.is_empty())

        # n-1
        # n-2
        # n-3
        # ...
        # 2
        # 1
        # 0

        for i in range(n):
            self.assertEqual(len(s), n-i)
            self.assertEqual(s.pop(), n-1-i)

        self.assertTrue(s.is_empty())

class TestListStack2(TestStack):
    def setUp(self):
        self.datastructure = ListStack2

unittest.main()