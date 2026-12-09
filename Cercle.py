"""Exercice 4 : sécuriser l'accès à un attribut avec une propriété."""

import math


class Cercle:
    def __init__(self, mesure_rayon: float):
        # Passe par le setter : la validation s'applique dès la construction
        self.mesure_rayon = mesure_rayon

    @property
    def mesure_rayon(self):
        return self._mesure_rayon

    @mesure_rayon.setter
    def mesure_rayon(self, valeur: float):
        if valeur <= 0:
            raise ValueError("Le rayon doit être strictement positif.")
        self._mesure_rayon = valeur

    def calculer_aire(self) -> float:
        return math.pi * self.mesure_rayon ** 2

    def calculer_perimetre(self) -> float:
        return 2 * math.pi * self.mesure_rayon

    def __str__(self):
        return f"Cercle(rayon={self.mesure_rayon})"


if __name__ == "__main__":
    disque = Cercle(5.0)
    print(disque.calculer_aire())
    try:
        disque.mesure_rayon = -10
    except ValueError as erreur:
        print(f"Erreur interceptée : {erreur}")