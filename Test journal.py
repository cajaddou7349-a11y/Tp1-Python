import os
import tempfile
import unittest

from Journal import JournalTaches


class TestJournalTaches(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.addCleanup(self.dossier.cleanup)
        self.chemin = os.path.join(self.dossier.name, "journal.txt")

    def lire(self):
        with open(self.chemin, encoding="utf-8") as lecture:
            return lecture.read()

    def test_ecriture_dans_le_fichier(self):
        with JournalTaches(self.chemin) as journal:
            journal.noter("Réviser la POO")
            journal.noter("Faire le TP 1")
        self.assertEqual(self.lire(), "- Réviser la POO\n- Faire le TP 1\n")

    def test_mode_ajout(self):
        with JournalTaches(self.chemin) as journal:
            journal.noter("Première")
        with JournalTaches(self.chemin) as journal:
            journal.noter("Seconde")
        self.assertEqual(self.lire(), "- Première\n- Seconde\n")

    def test_fichier_ferme_a_la_sortie(self):
        with JournalTaches(self.chemin) as journal:
            flux = journal.flux
            self.assertFalse(flux.closed)
        self.assertTrue(flux.closed)

    def test_noter_hors_with(self):
        journal = JournalTaches(self.chemin)
        with self.assertRaises(RuntimeError):
            journal.noter("Interdit")

    def test_noter_apres_la_sortie_du_with(self):
        with JournalTaches(self.chemin) as journal:
            pass
        with self.assertRaises(RuntimeError):
            journal.noter("Trop tard")

    def test_fermeture_et_propagation_en_cas_d_exception(self):
        flux = None
        with self.assertRaises(KeyError):
            with JournalTaches(self.chemin) as journal:
                flux = journal.flux
                journal.noter("Avant l'erreur")
                raise KeyError("boom")
        self.assertTrue(flux.closed)
        self.assertEqual(self.lire(), "- Avant l'erreur\n")


if __name__ == "__main__":
    unittest.main(verbosity=2)