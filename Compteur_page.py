"""Exercice 1 : attribut de classe vs attribut d'instance."""


class CompteurPage:
    # Attribut de classe : partagé par toutes les pages
    cumul_global = 0

    def __init__(self, titre_page):
        # Attributs d'instance : propres à chaque page
        self.titre_page = titre_page
        self.nb_visites = 0

    def enregistrer_visite(self):
        self.nb_visites += 1
        CompteurPage.cumul_global += 1

    def resume(self):
        return (
            f"Page '{self.titre_page}': {self.nb_visites} visites. "
            f"Total global: {CompteurPage.cumul_global}"
        )


if __name__ == "__main__":
    accueil = CompteurPage("Accueil")
    contact = CompteurPage("Contact")
    accueil.enregistrer_visite()
    accueil.enregistrer_visite()
    contact.enregistrer_visite()
    print(accueil.resume())
    print(contact.resume())
    print(CompteurPage.cumul_global)