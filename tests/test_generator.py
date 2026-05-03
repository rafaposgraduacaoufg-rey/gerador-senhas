import unittest
from app.generator import PasswordGenerator


class TestPasswordGenerator(unittest.TestCase):
    def test_aleatoria_tamanho_padrao(self):
        senha = PasswordGenerator.aleatoria()
        self.assertEqual(len(senha), 16)

    def test_alfanumerica_sem_simbolos(self):
        senha = PasswordGenerator.alfanumerica(12)
        self.assertEqual(len(senha), 12)
        self.assertTrue(all(c.isalnum() for c in senha))

    def test_complexa_com_elementos_validos(self):
        senha = PasswordGenerator.complexa(12)
        self.assertEqual(len(senha), 12)
        self.assertTrue(any(c.isupper() for c in senha))
        self.assertTrue(any(c.islower() for c in senha))
        self.assertTrue(any(c.isdigit() for c in senha))

    def test_hexadecimal_formato(self):
        senha = PasswordGenerator.hexadecimal(16)
        self.assertEqual(len(senha), 16)
        self.assertTrue(all(c in "0123456789abcdef" for c in senha))

    def test_pin_apenas_digitos(self):
        senha = PasswordGenerator.pin(6)
        self.assertEqual(len(senha), 6)
        self.assertTrue(senha.isdigit())


if __name__ == "__main__":
    unittest.main()
