import math
import unittest

from Cercle import Cercle


class TestCercle(unittest.TestCase):
    def test_aire(self):
        self.assertAlmostEqual(Cercle(5.0).calculer_aire(), 25 * math.pi)

    def test_perimetre(self):
        self.assertAlmostEqual(Cercle(5.0).calculer_perimetre(), 10 * math.pi)

    def test_modification_valide(self):
        disque = Cercle(1)
        disque.mesure_rayon = 3
        self.assertEqual(disque.mesure_rayon, 3)

    def test_modification_invalide_conserve_l_ancienne_valeur(self):
        disque = Cercle(5.0)
        with self.assertRaises(ValueError) as ctx:
            disque.mesure_rayon = -10
        self.assertEqual(str(ctx.exception), "Le rayon doit être strictement positif.")
        self.assertEqual(disque.mesure_rayon, 5.0)

    def test_construction_invalide(self):
        for valeur in (0, -1):
            with self.subTest(valeur=valeur):
                with self.assertRaises(ValueError):
                    Cercle(valeur)

    def test_str(self):
        self.assertEqual(str(Cercle(2.5)), "Cercle(rayon=2.5)")


if __name__ == "__main__":
    unittest.main(verbosity=2)