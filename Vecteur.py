"""Exercice 8 : surcharge d'opérateurs."""


class Vecteur2D:
    def __init__(self, abscisse: float, ordonnee: float):
        self.abscisse = abscisse
        self.ordonnee = ordonnee

    def __add__(self, second):
        if not isinstance(second, Vecteur2D):
            return NotImplemented
        return Vecteur2D(self.abscisse + second.abscisse, self.ordonnee + second.ordonnee)

    def __sub__(self, second):
        if not isinstance(second, Vecteur2D):
            return NotImplemented
        return Vecteur2D(self.abscisse - second.abscisse, self.ordonnee - second.ordonnee)

    def __mul__(self, facteur: float):
        if not isinstance(facteur, (int, float)):
            return NotImplemented
        return Vecteur2D(self.abscisse * facteur, self.ordonnee * facteur)

    def __eq__(self, second: object) -> bool:
        if not isinstance(second, Vecteur2D):
            return False
        return self.abscisse == second.abscisse and self.ordonnee == second.ordonnee

    def __hash__(self):
        # Nécessaire dès qu'on redéfinit __eq__ : cohérent avec l'égalité
        return hash((self.abscisse, self.ordonnee))

    def __repr__(self):
        return f"Vecteur2D({self.abscisse}, {self.ordonnee})"


if __name__ == "__main__":
    u = Vecteur2D(1, 2)
    w = Vecteur2D(3, 4)
    print(u + w)
    print(w - u)
    print(u * 2)
    print(u == Vecteur2D(1, 2))