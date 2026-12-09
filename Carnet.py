"""Exercice 3 (2/2) : le carnet d'adresses."""

from Contact import Contact


class Carnet:
    def __init__(self):
        self.fiches = []

    def inscrire(self, fiche: Contact):
        self.fiches.append(fiche)

    def rechercher(self, fragment: str) -> list:
        """Contacts dont le nom contient `fragment` (sans tenir compte de la casse)."""
        fragment = fragment.lower()
        return [f for f in self.fiches if fragment in f.nom_complet.lower()]

    def __len__(self):
        return len(self.fiches)


if __name__ == "__main__":
    mon_carnet = Carnet()
    alice = Contact("Alice Dupont", "0612345678", "alice@example.com")
    mon_carnet.inscrire(alice)
    mon_carnet.inscrire(Contact("Bob Martin", "0698765432", "bob@example.com"))
    print(alice.premiere_lettre)
    print(mon_carnet.rechercher("ali"))
    print(len(mon_carnet))