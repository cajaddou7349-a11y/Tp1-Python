import unittest

from Validateurs import Rectangle, exiger_positifs


class TestRectangle(unittest.TestCase):
    def setUp(self):
        self.plaque = Rectangle(5, 10)

    def test_surface_par_defaut(self):
        self.assertEqual(self.plaque.surface(), 50.0)

    def test_surface_avec_coefficient(self):
        self.assertEqual(self.plaque.surface(2), 100.0)

    def test_coefficient_negatif(self):
        with self.assertRaises(ValueError) as ctx:
            self.plaque.surface(-1)
        self.assertEqual(
            str(ctx.exception), "L'argument à l'index 1 doit être un nombre positif."
        )

    def test_coefficient_nul(self):
        with self.assertRaises(ValueError):
            self.plaque.surface(0)

    def test_coefficient_passe_par_nom(self):
        self.assertEqual(self.plaque.surface(coefficient=3), 150.0)
        with self.assertRaises(ValueError):
            self.plaque.surface(coefficient=-3)

    def test_type_invalide(self):
        with self.assertRaises(ValueError):
            self.plaque.surface("2")
        with self.assertRaises(ValueError):
            self.plaque.surface(True)

    def test_construction_invalide(self):
        with self.assertRaises(ValueError) as ctx:
            Rectangle(-1, 2)
        self.assertIn("index 1", str(ctx.exception))
        with self.assertRaises(ValueError) as ctx:
            Rectangle(2, 0)
        self.assertIn("index 2", str(ctx.exception))
        with self.assertRaises(ValueError):
            Rectangle(base=2, profondeur=-5)

    def test_appel_incorrect_laisse_python_signaler_l_erreur(self):
        with self.assertRaises(TypeError):
            self.plaque.surface(1, 2, 3)


class TestDecorateur(unittest.TestCase):
    def test_functools_wraps(self):
        @exiger_positifs(0)
        def doubler(n):
            """Double n."""
            return n * 2

        self.assertEqual(doubler.__name__, "doubler")
        self.assertEqual(doubler.__doc__, "Double n.")
        self.assertEqual(doubler(4), 8)

    def test_fonction_simple(self):
        @exiger_positifs(0, 1)
        def somme(a, b):
            return a + b

        self.assertEqual(somme(1, 2.5), 3.5)
        with self.assertRaises(ValueError):
            somme(1, -2)

    def test_rang_hors_limites_detecte_a_la_decoration(self):
        with self.assertRaises(ValueError):

            @exiger_positifs(5)
            def f(a):
                return a


if __name__ == "__main__":
    unittest.main(verbosity=2)