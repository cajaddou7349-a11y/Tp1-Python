import unittest

from Compteur_page import CompteurPage


class TestCompteurPage(unittest.TestCase):
    def setUp(self):
        CompteurPage.cumul_global = 0  # état global remis à zéro avant chaque test
        self.accueil = CompteurPage("Accueil")
        self.contact = CompteurPage("Contact")

    def test_creation_sans_visite(self):
        self.assertEqual(self.accueil.nb_visites, 0)
        self.assertEqual(CompteurPage.cumul_global, 0)

    def test_compteurs_d_instance_independants(self):
        self.accueil.enregistrer_visite()
        self.accueil.enregistrer_visite()
        self.contact.enregistrer_visite()
        self.assertEqual(self.accueil.nb_visites, 2)
        self.assertEqual(self.contact.nb_visites, 1)

    def test_cumul_partage_entre_instances(self):
        self.accueil.enregistrer_visite()
        self.accueil.enregistrer_visite()
        self.contact.enregistrer_visite()
        self.assertEqual(CompteurPage.cumul_global, 3)
        self.assertEqual(self.accueil.cumul_global, self.contact.cumul_global)

    def test_resume(self):
        self.accueil.enregistrer_visite()
        self.assertEqual(
            self.accueil.resume(),
            "Page 'Accueil': 1 visites. Total global: 1",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)