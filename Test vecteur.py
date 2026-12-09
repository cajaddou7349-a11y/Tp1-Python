import unittest

from Vecteur import Vecteur2D


class TestVecteur2D(unittest.TestCase):
    def setUp(self):
        self.u = Vecteur2D(1, 2)
        self.w = Vecteur2D(3, 4)

    def test_addition(self):
        self.assertEqual(self.u + self.w, Vecteur2D(4, 6))

    def test_soustraction(self):
        self.assertEqual(self.w - self.u, Vecteur2D(2, 2))

    def test_multiplication_par_un_scalaire(self):
        self.assertEqual(self.u * 2, Vecteur2D(2, 4))

    def test_operations_ne_modifient_pas_les_operandes(self):
        _ = self.u + self.w
        self.assertEqual(self.u, Vecteur2D(1, 2))

    def test_egalite(self):
        self.assertTrue(self.u == Vecteur2D(1, 2))
        self.assertFalse(self.u == self.w)
        self.assertTrue(self.u != self.w)

    def test_egalite_avec_un_autre_type(self):
        self.assertFalse(self.u == (1, 2))

    def test_hash_coherent_avec_egalite(self):
        self.assertEqual(hash(self.u), hash(Vecteur2D(1, 2)))
        self.assertEqual(len({self.u, Vecteur2D(1, 2), self.w}), 2)

    def test_operandes_invalides(self):
        with self.assertRaises(TypeError):
            self.u + 5
        with self.assertRaises(TypeError):
            self.u * "a"

    def test_repr(self):
        self.assertEqual(repr(self.u), "Vecteur2D(1, 2)")


if __name__ == "__main__":
    unittest.main(verbosity=2)