import unittest
from scripts.mod import find_idle
class T(unittest.TestCase):
    def test_idle(self): self.assertEqual(find_idle([{"id":"i-1","cpu":1.2},{"id":"i-2","cpu":40.0}]), ["i-1"])
