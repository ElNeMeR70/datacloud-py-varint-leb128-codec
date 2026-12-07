import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(core.decode_uvarint(core.encode_uvarint(300)), 300)
if __name__=='__main__': unittest.main()
