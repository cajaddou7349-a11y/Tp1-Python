"""Exercice 3 (1/2) : la classe Contact et sa propriété dérivée."""


class Contact:
    def __init__(self, nom_complet: str, numero: str, courriel: str):
        self.nom_complet = nom_complet
        self.numero = numero
        self.courriel = courriel

    @property
    def premiere_lettre(self):
        """Première lettre du nom, en majuscule ('' si le nom est vide)."""
        return self.nom_complet[0].upper() if self.nom_complet else ""

    def __repr__(self):
        return f"Contact(nom='{self.nom_complet}', email='{self.courriel}')"