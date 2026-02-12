import unittest
from remove_characters import remove_characters

class Test(unittest.TestCase):

    def test_remove_characters(self):
        """Tests if the remove_characters function works"""
        str1 = "Dominic Rossi"
        str2 = "i"
        self.assertEqual(remove_characters(str1, str2), "Domnc Ross")


if __name__ == '__main__':
    unittest.main()