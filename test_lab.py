import unittest
from lab import *

class LabTests(unittest.TestCase):
    def test_escape(self): self.assertEqual(resolve({'a/b':{'~x': 3}},'/a~1b/~0x'),3)
    def test_list_root(self):
        self.assertEqual(resolve([1,2],'/1'),2)
        self.assertEqual(resolve(7,''),7)
    def test_bad_escape(self):
        with self.assertRaises(ValueError): resolve({},'/~2')
