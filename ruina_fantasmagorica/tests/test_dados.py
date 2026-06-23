import unittest
from unittest.mock import patch

from ruina_fantasmagorica.src.ruina_fantasmagorica.dados import rolar_dado, calcular_critico, gerar_dano

    
class TestDados(unittest.TestCase):

    @patch("ruina_fantasmagorica.src.ruina_fantasmagorica.dados.random.randint")
    def test_rolar_dado(self, mock_randint):
        mock_randint.return_value = 15

        resultado = rolar_dado()

        self.assertEqual(resultado, 15)
        mock_randint.assert_called_once()

    def test_calcular_critico_true(self):
        resultado = calcular_critico(20)
        self.assertTrue(resultado)

    def test_calcular_critico_false(self):
        resultado = calcular_critico(10)
        self.assertFalse(resultado)

    @patch("ruina_fantasmagorica.src.ruina_fantasmagorica.dados.random.randint")
    def test_gerar_dano_normal(self, mock_randint):
        mock_randint.return_value = 8

        dano = gerar_dano(base=5, multiplicador=1)

        self.assertEqual(dano, 13)

    @patch("ruina_fantasmagorica.src.ruina_fantasmagorica.dados.random.randint")
    def test_gerar_dano_variacao(self, mock_randint):
        mock_randint.return_value = 2

        dano = gerar_dano(base=10, multiplicador=2)

        self.assertEqual(dano, 22)


if __name__ == "__main__":
    unittest.main()