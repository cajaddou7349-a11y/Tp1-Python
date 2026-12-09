import unittest

from Carnet import Carnet
from Contact import Contact


class TestContact(unittest.TestCase):
    def test_premiere_lettre(self):
        self.assertEqual(Contact("alice", "06", "a@x.com").premiere_lettre, "A")

    def test_premiere_lettre_nom_vide(self):
        self.assertEqual(Contact("", "06", "a@x.com").premiere_lettre, "")

    def test_premiere_lettre_est_une_propriete(self):
        with self.assertRaises(AttributeError):
            Contact("Alice", "06", "a@x.com").premiere_lettre = "Z"

    def test_repr(self):
        self.assertEqual(
            repr(Contact("Alice Dupont", "06", "alice@example.com")),
            "Contact(nom='Alice Dupont', email='alice@example.com')",
        )


class TestCarnet(unittest.TestCase):
    def setUp(self):
        self.carnet = Carnet()
        self.alice = Contact("Alice Dupont", "0612345678", "alice@example.com")
        self.bob = Contact("Bob Martin", "0698765432", "bob@example.com")
        self.carnet.inscrire(self.alice)
        self.carnet.inscrire(self.bob)

    def test_longueur(self):
        self.assertEqual(len(self.carnet), 2)
        self.assertEqual(len(Carnet()), 0)

    def test_recherche_partielle(self):
        self.assertEqual(self.carnet.rechercher("ali"), [self.alice])

    def test_recherche_insensible_a_la_casse(self):
        self.assertEqual(self.carnet.rechercher("MARTIN"), [self.bob])

    def test_recherche_plusieurs_resultats(self):
        self.assertEqual(self.carnet.rechercher("a"), [self.alice, self.bob])

    def test_recherche_sans_resultat(self):
        self.assertEqual(self.carnet.rechercher("zzz"), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)