"""Exercice 9 : classe de données avec dataclasses."""

from dataclasses import dataclass, field
from typing import List


@dataclass
class Produit:
    intitule: str
    tarif: float
    exemplaires: int = 0
    etiquettes: List[str] = field(default_factory=list)

    def montant_total(self) -> float:
        return self.tarif * self.exemplaires


if __name__ == "__main__":
    cafe = Produit("Café", 5.5, 10, ["boisson", "chaud"])
    print(cafe)
    print(cafe == Produit("Café", 5.5, 10, ["boisson", "chaud"]))
    print(cafe.montant_total())
    print(Produit("Thé", 3.0).etiquettes)