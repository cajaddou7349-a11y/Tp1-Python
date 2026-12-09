import dataclasses
import unittest

from Produit import Produit


class TestProduit(unittest.TestCase):
    def test_est_une_dataclass(self):
        self.assertTrue(dataclasses.is_dataclass(Produit))

    def test_repr_genere(self):
        cafe = Produit("Café", 5.5, 10, ["boisson", "chaud"])
        self.assertEqual(
            repr(cafe),
            "Produit(intitule='Café', tarif=5.5, exemplaires=10, "
            "etiquettes=['boisson', 'chaud'])",
        )

    def test_egalite_par_valeurs(self):
        a = Produit("Café", 5.5, 10, ["boisson", "chaud"])
        b = Produit("Café", 5.5, 10, ["boisson", "chaud"])
        self.assertEqual(a, b)
        self.assertIsNot(a, b)

    def test_difference(self):
        self.assertNotEqual(Produit("Café", 5.5), Produit("Thé", 3.0))

    def test_montant_total(self):
        self.assertAlmostEqual(Produit("Café", 5.5, 10).montant_total(), 55.0)

    def test_valeurs_par_defaut(self):
        the = Produit("Thé", 3.0)
        self.assertEqual(the.exemplaires, 0)
        self.assertEqual(the.etiquettes, [])
        self.assertEqual(the.montant_total(), 0)

    def test_listes_par_defaut_non_partagees(self):
        a = Produit("A", 1.0)
        b = Produit("B", 1.0)
        a.etiquettes.append("promo")
        self.assertEqual(b.etiquettes, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)