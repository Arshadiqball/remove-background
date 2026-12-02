import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import remove_background as m
class T(unittest.TestCase):
    def test_keeps_foreground(self):
        mask = m.cut(2, 1, [(0, 0, 0), (200, 10, 10)])
        self.assertEqual(mask, [0, 1])
    def test_all_background(self):
        with self.assertRaises(ValueError):
            m.cut(1, 1, [(0, 0, 0)])
    def test_bad_size(self):
        with self.assertRaises(ValueError):
            m.cut(2, 2, [(0, 0, 0)])
