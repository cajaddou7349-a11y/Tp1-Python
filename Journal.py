"""Exercice 5 : gestionnaire de contexte personnalisé."""


class JournalTaches:
    def __init__(self, chemin: str = "journal.txt"):
        self.chemin = chemin
        self.flux = None

    def __enter__(self):
        self.flux = open(self.chemin, "a", encoding="utf-8")
        return self

    def __exit__(self, type_exc, valeur_exc, trace_exc):
        if self.flux:
            self.flux.close()
            self.flux = None  # le journal n'est plus utilisable hors du bloc with
        return False  # les exceptions éventuelles sont propagées

    def noter(self, texte: str):
        if self.flux is None:
            raise RuntimeError("Le journal n'est pas ouvert. Utilisez 'with'.")
        self.flux.write(f"- {texte}\n")


if __name__ == "__main__":
    with JournalTaches("taches_demo.txt") as mon_journal:
        mon_journal.noter("Réviser la POO")
        mon_journal.noter("Faire le TP 1")

    with open("taches_demo.txt", "r", encoding="utf-8") as lecture:
        print(lecture.read())