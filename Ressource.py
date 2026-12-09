"""Exercice 7 : cycle de vie d'un objet (__init__ / __del__)."""


class Ressource:
    def __init__(self, libelle: str):
        self.libelle = libelle
        print(f"[INIT] Création de la ressource '{libelle}'")

    def __del__(self):
        print(f"[DEL] Destruction de la ressource '{self.libelle}'")

    def exploiter(self):
        print(f"[USE] Utilisation de '{self.libelle}'")


if __name__ == "__main__":
    import gc

    fichier_donnees = Ressource("Fichier de données")
    fichier_donnees.exploiter()
    del fichier_donnees
    gc.collect()