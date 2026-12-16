import unittest
from caesar_cipher import encrypt, decrypt, caesar
class TestCaesarCipher(unittest.TestCase):
    def test_round_trip(self): self.assertEqual(decrypt(encrypt('Hello, World!',3),3),'Hello, World!')
    def test_case_punct(self): self.assertEqual(encrypt('Abc XyZ!',1),'Bcd YzA!')
    def test_rot13(self): self.assertEqual(decrypt('Pbhentr vf sbhaq va hayvxryl cynprf.',13),'Courage is found in unlikely places.')
    def test_invalid(self):
        self.assertEqual(caesar(123,3),'Text must be a string value.')
        self.assertEqual(caesar('abc',0),'Shift must be an integer between 1 and 25.')
        self.assertEqual(caesar('abc',True),'Shift must be an integer value.')
if __name__=='__main__': unittest.main()
