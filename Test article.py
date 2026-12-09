import unittest

from Article import Article


class TestArticle(unittest.TestCase):
    def setUp(self):
        self.clavier = Article("REF-001", "Clavier Mécanique", 89.99, 10)

    def test_valeur_du_stock(self):
        self.assertAlmostEqual(self.clavier.valeur_du_stock(), 899.9)

    def test_valeur_du_stock_ne_modifie_pas_l_objet(self):
        self.clavier.valeur_du_stock()
        self.assertEqual(self.clavier.quantite_en_stock, 10)

    def test_reapprovisionner(self):
        self.clavier.reapprovisionner(5)
        self.assertEqual(self.clavier.quantite_en_stock, 15)

    def test_reapprovisionner_quantite_negative(self):
        with self.assertRaises(ValueError) as ctx:
            self.clavier.reapprovisionner(-1)
        self.assertEqual(str(ctx.exception), "La quantité ajoutée ne peut pas être négative.")
        self.assertEqual(self.clavier.quantite_en_stock, 10)

    def test_reapprovisionner_zero_accepte(self):
        self.clavier.reapprovisionner(0)
        self.assertEqual(self.clavier.quantite_en_stock, 10)

    def test_str(self):
        self.clavier.reapprovisionner(5)
        self.assertEqual(
            str(self.clavier),
            "[REF-001] Clavier Mécanique - Stock: 15 - Prix HT: 89.99€",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)