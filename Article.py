"""Exercice 2 : encapsuler données métier et calculs."""


class Article:
    def __init__(self, code: str, libelle: str, tarif_ht: float, quantite_en_stock: int):
        self.code = code
        self.libelle = libelle
        self.tarif_ht = tarif_ht
        self.quantite_en_stock = quantite_en_stock

    def valeur_du_stock(self) -> float:
        """Valeur totale du stock en HT (méthode pure : ne modifie rien)."""
        return self.tarif_ht * self.quantite_en_stock

    def reapprovisionner(self, unites: int):
        """Ajoute des unités au stock ; refuse les quantités négatives."""
        if unites < 0:
            raise ValueError("La quantité ajoutée ne peut pas être négative.")
        self.quantite_en_stock += unites

    def __str__(self):
        return (
            f"[{self.code}] {self.libelle} - Stock: {self.quantite_en_stock} "
            f"- Prix HT: {self.tarif_ht:.2f}€"
        )


if __name__ == "__main__":
    clavier = Article("REF-001", "Clavier Mécanique", 89.99, 10)
    print(clavier.valeur_du_stock())
    clavier.reapprovisionner(5)
    print(clavier)