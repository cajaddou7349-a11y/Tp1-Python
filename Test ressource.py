import contextlib
import gc
import io
import unittest

from Ressource import Ressource


class TestRessource(unittest.TestCase):
    def test_cycle_de_vie_complet(self):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            ressource = Ressource("Fichier de données")
            ressource.exploiter()
            del ressource
            gc.collect()
        self.assertEqual(
            sortie.getvalue().splitlines(),
            [
                "[INIT] Création de la ressource 'Fichier de données'",
                "[USE] Utilisation de 'Fichier de données'",
                "[DEL] Destruction de la ressource 'Fichier de données'",
            ],
        )

    def test_destruction_en_fin_de_portee(self):
        sortie = io.StringIO()

        def travailler():
            Ressource("Temporaire")

        with contextlib.redirect_stdout(sortie):
            travailler()
            gc.collect()
        self.assertIn("[DEL] Destruction de la ressource 'Temporaire'", sortie.getvalue())

    def test_libelle_conserve(self):
        with contextlib.redirect_stdout(io.StringIO()):
            ressource = Ressource("X")
            self.assertEqual(ressource.libelle, "X")
            del ressource  # détruite ici, donc son message reste capturé


if __name__ == "__main__":
    unittest.main(verbosity=2)