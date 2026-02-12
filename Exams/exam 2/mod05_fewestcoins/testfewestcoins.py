from fewestcoins import fewestcoins_recr as fc
import unittest


class TestFewestCoins(unittest.TestCase):
    def test_base(self):
        """A few simple test cases which work even with greedy approaches"""
        coins = [1, 5, 10, 25]
        for amt in coins:
            self.assertEqual(fc(amt=amt, coins=coins), 1)

    def test_greedy(self):
        """A few test cases which work even with greedy approaches"""
        coins = [1, 5, 10, 25]

        # amt: 1-5        
        self.assertEqual(fc(amt=1, coins=coins), 1)
        self.assertEqual(fc(amt=2, coins=coins), 2)
        self.assertEqual(fc(amt=3, coins=coins), 3)
        self.assertEqual(fc(amt=4, coins=coins), 4)
        self.assertEqual(fc(amt=5, coins=coins), 1)

        # amt: 6-10
        self.assertEqual(fc(amt=6, coins=coins), 2)
        self.assertEqual(fc(amt=7, coins=coins), 3)
        self.assertEqual(fc(amt=8, coins=coins), 4)
        self.assertEqual(fc(amt=9, coins=coins), 5)
        self.assertEqual(fc(amt=10, coins=coins), 1)

        # amt: 11-25
        self.assertEqual(fc(amt=11, coins=coins), 2)
        self.assertEqual(fc(amt=12, coins=coins), 3)
        self.assertEqual(fc(amt=13, coins=coins), 4)
        self.assertEqual(fc(amt=14, coins=coins), 5)
        self.assertEqual(fc(amt=15, coins=coins), 2)
        self.assertEqual(fc(amt=16, coins=coins), 3)
        self.assertEqual(fc(amt=17, coins=coins), 4)
        self.assertEqual(fc(amt=18, coins=coins), 5)
        self.assertEqual(fc(amt=19, coins=coins), 6)
        self.assertEqual(fc(amt=20, coins=coins), 2)
        self.assertEqual(fc(amt=21, coins=coins), 3)
        self.assertEqual(fc(amt=22, coins=coins), 4)
        self.assertEqual(fc(amt=23, coins=coins), 5)
        self.assertEqual(fc(amt=24, coins=coins), 6)
        self.assertEqual(fc(amt=25, coins=coins), 1)

        # a few extra amounts
        self.assertEqual(fc(amt=40, coins=coins), 3)
        self.assertEqual(fc(amt=50, coins=coins), 2)
        self.assertEqual(fc(amt=60, coins=coins), 3)
        self.assertEqual(fc(amt=63, coins=coins), 6)

    def test_noncanonical(self):
        """Non-canonical coin lists (i.e. greedy algs should fail some of these)"""
        coins = [1, 5, 10, 20]
        # amt: 1-5        
        self.assertEqual(fc(amt=1, coins=coins), 1)
        self.assertEqual(fc(amt=2, coins=coins), 2)
        self.assertEqual(fc(amt=3, coins=coins), 3)
        self.assertEqual(fc(amt=4, coins=coins), 4)
        self.assertEqual(fc(amt=5, coins=coins), 1)

        # amt: 6-10
        self.assertEqual(fc(amt=6, coins=coins), 2)
        self.assertEqual(fc(amt=7, coins=coins), 3)
        self.assertEqual(fc(amt=8, coins=coins), 4)
        self.assertEqual(fc(amt=9, coins=coins), 5)
        self.assertEqual(fc(amt=10, coins=coins), 1)

        # amt: 11-25
        self.assertEqual(fc(amt=11, coins=coins), 2)
        self.assertEqual(fc(amt=12, coins=coins), 3)
        self.assertEqual(fc(amt=13, coins=coins), 4)
        self.assertEqual(fc(amt=14, coins=coins), 5)
        self.assertEqual(fc(amt=15, coins=coins), 2)
        self.assertEqual(fc(amt=16, coins=coins), 3)
        self.assertEqual(fc(amt=17, coins=coins), 4)
        self.assertEqual(fc(amt=18, coins=coins), 5)
        self.assertEqual(fc(amt=19, coins=coins), 6)
        self.assertEqual(fc(amt=20, coins=coins), 1)
        self.assertEqual(fc(amt=21, coins=coins), 2)
        self.assertEqual(fc(amt=22, coins=coins), 3)
        self.assertEqual(fc(amt=23, coins=coins), 4)
        self.assertEqual(fc(amt=24, coins=coins), 5)
        self.assertEqual(fc(amt=25, coins=coins), 2)

        # a few extra amounts
        self.assertEqual(fc(amt=40, coins=coins), 2)
        self.assertEqual(fc(amt=50, coins=coins), 3)
        self.assertEqual(fc(amt=60, coins=coins), 3)
        self.assertEqual(fc(amt=63, coins=coins), 6)


if __name__ == '__main__':
    unittest.main()