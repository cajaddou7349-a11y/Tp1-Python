import unittest

from Convertisseur import Convertisseur


class TestConvertisseur(unittest.TestCase):
    def setUp(self):
        Convertisseur.cours_eur_dh = 10.9  # remise à l'état initial
        self.addCleanup(setattr, Convertisseur, "cours_eur_dh", 10.9)

    def test_euros_en_dh_sans_instance(self):
        self.assertAlmostEqual(Convertisseur.euros_en_dh(100), 1090.0)

    def test_appel_depuis_une_instance(self):
        self.assertAlmostEqual(Convertisseur().euros_en_dh(50), 545.0)

    def test_definir_cours_puis_conversion(self):
        Convertisseur.definir_cours(11.0)
        self.assertEqual(Convertisseur.cours_eur_dh, 11.0)
        self.assertAlmostEqual(Convertisseur.dh_en_euros(110), 10.0)
        self.assertAlmostEqual(Convertisseur.euros_en_dh(50), 550.0)

    def test_cours_invalide(self):
        for valeur in (0, -3):
            with self.subTest(valeur=valeur):
                with self.assertRaises(ValueError):
                    Convertisseur.definir_cours(valeur)
        self.assertEqual(Convertisseur.cours_eur_dh, 10.9)

    def test_aller_retour(self):
        dh = Convertisseur.euros_en_dh(42)
        self.assertAlmostEqual(Convertisseur.dh_en_euros(dh), 42)


if __name__ == "__main__":
    unittest.main(verbosity=2)