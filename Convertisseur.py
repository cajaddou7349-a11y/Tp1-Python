"""Exercice 6 : méthodes statiques et méthodes de classe."""


class Convertisseur:
    # Attribut de classe : cours EUR -> DH
    cours_eur_dh = 10.9

    @staticmethod
    def euros_en_dh(montant_eur: float) -> float:
        return montant_eur * Convertisseur.cours_eur_dh

    @classmethod
    def definir_cours(cls, nouveau_cours: float):
        if nouveau_cours <= 0:
            raise ValueError("Le taux doit être positif.")
        cls.cours_eur_dh = nouveau_cours

    @classmethod
    def dh_en_euros(cls, montant_dh: float) -> float:
        return montant_dh / cls.cours_eur_dh


if __name__ == "__main__":
    print(Convertisseur.euros_en_dh(100))
    Convertisseur.definir_cours(11.0)
    print(Convertisseur.dh_en_euros(110))
    outil = Convertisseur()
    print(outil.euros_en_dh(50))