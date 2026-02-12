import unittest, random
random.seed(658)
from quickselect import quickselect

class TestQuickselect(unittest.TestCase):
    def test_quickselect(self):
        """Ensures we always find the correct answer, regardless of list size"""
        max_size =100
        for n in range(100):

            for k in range(n):
                # Setup lists
                L = [random.randint(0, n) for i in range(n)]
                L2 = L[:]
                L2.sort()

                # Test
                expected = L2[k]
                sol = quickselect(L, k)
                
                self.assertEqual(expected, sol)

if __name__ == '__main__':
    unittest.main()