import unittest

from ruina_fantasmagorica.src.ruina_fantasmagorica.regras import (
calcular_vida,
esta_vivo,
curar,
upar_nivel,
caminho
)

class TestRegras(unittest.TestCase):

    def test_calcular_vida(self):
        self.assertEqual(calcular_vida(10, 5), 5)

    def test_calcular_vida_zero(self):
        self.assertEqual(calcular_vida(10, 20), 0)

    def test_calcular_vida_dano_negativo(self):
        with self.assertRaises(ValueError):
            calcular_vida(10, -1)

    def test_esta_vivo(self):
        self.assertTrue(esta_vivo(10))

    def test_esta_morto(self):
        self.assertFalse(esta_vivo(0))

    def test_curar(self):
        self.assertEqual(curar(10, 5), 15)

    def test_curar_erro(self):
        with self.assertRaises(ValueError):
            curar(10, -5)

    def test_upar(self):
        self.assertEqual(upar_nivel(1, 20), (2, 30))

    def test_upar_erro(self):
        with self.assertRaises(ValueError):
            upar_nivel(-1, 20)

    def test_caminho_floresta(self):
        self.assertIn(
            "floresta",
            caminho("Floresta").lower()
        )

    def test_caminho_montanha(self):
        self.assertIn(
            "montanha",
            caminho("Montanha").lower()
        )

    def test_caminho_caverna(self):
        self.assertIn(
            "caverna",
            caminho("Caverna").lower()
        )

    def test_caminho_erro(self):
        with self.assertRaises(ValueError):
            caminho("Praia")

if __name__ == "__main__":
    unittest.main()