import unittest

from ruina_fantasmagorica.src.ruina_fantasmagorica.personagens import (
Personagem,
Mago,
Arqueiro,
Cavaleiro
)

class TestPersonagens(unittest.TestCase):

    def test_personagem_base(self):
        personagem = Personagem(
        "Teste",
        "guerreiro",
        50,
        20,
        10,
        15,
        5
    )

        self.assertEqual(personagem.nome, "Teste")
        self.assertEqual(personagem.vida, 50)
        self.assertEqual(personagem.nivel, 1)

    def test_mago_criado(self):
        mago = Mago("Merlin")

        self.assertEqual(mago.nome, "Merlin")
        self.assertEqual(mago.classe, "mago")
        self.assertEqual(mago.vida, 30)

    def test_arqueiro_criado(self):
        arqueiro = Arqueiro("Legolas")

        self.assertEqual(arqueiro.classe, "arqueiro")
        self.assertEqual(arqueiro.vida, 40)

    def test_cavaleiro_criado(self):
        cavaleiro = Cavaleiro("Lancelot", "machado")

        self.assertEqual(cavaleiro.nome, "Lancelot")
        self.assertEqual(cavaleiro.classe, "cavaleiro")
        self.assertEqual(cavaleiro.vida, 55)
        self.assertEqual(cavaleiro.armadura, 50)
        self.assertEqual(cavaleiro.velocidade, 10)
        self.assertEqual(cavaleiro.ca, 16)
        self.assertEqual(cavaleiro.modificador_ataque, 5)

    def test_cavaleiro_espada(self):
        cavaleiro = Cavaleiro("Arthur", "espada")

        self.assertEqual(cavaleiro.arma, "espada")
        self.assertEqual(cavaleiro.bonus_dano, 2)

    def test_cavaleiro_machado(self):
        cavaleiro = Cavaleiro("Thor", "machado")

        self.assertEqual(cavaleiro.arma, "machado")
        self.assertEqual(cavaleiro.bonus_dano, 4)

    def test_cavaleiro_arma_invalida(self):
        with self.assertRaises(ValueError):
            Cavaleiro("Arthur", "lança")

    def test_sofrer_dano(self):
        mago = Mago("Merlin")

        mago.sofrer_dano(10)

        self.assertEqual(mago.vida, 20)

    def test_vivo(self):
        mago = Mago("Merlin")

        self.assertTrue(mago.vivo())

    def test_morto(self):
        mago = Mago("Merlin")

        mago.sofrer_dano(100)

        self.assertFalse(mago.vivo())

    def test_curar_personagem(self):
        mago = Mago("Merlin")

        mago.sofrer_dano(10)
        mago.curar_personagem(5)

        self.assertEqual(mago.vida, 25)

    def test_subir_nivel(self):
        mago = Mago("Merlin")

        mago.subir_nivel()

        self.assertEqual(mago.nivel, 2)
        self.assertEqual(mago.vida, 40)

if __name__ == "__main__":
    unittest.main()