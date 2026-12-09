"""Exercice 10 : décorateur de validation des arguments."""

import functools
import inspect


def exiger_positifs(*rangs: int):
    """Vérifie que les arguments aux rangs donnés sont des nombres > 0.

    Le rang 0 est `self` pour une méthode ; le rang 1 est donc le premier
    argument réel. Fonctionne aussi quand l'argument est passé par nom.
    """

    def enveloppe(fonction):
        signature = inspect.signature(fonction)
        noms = list(signature.parameters)
        for rang in rangs:
            if not 0 <= rang < len(noms):
                raise ValueError(
                    f"Rang {rang} invalide pour {fonction.__name__}() "
                    f"({len(noms)} paramètres)."
                )

        @functools.wraps(fonction)
        def controle(*args, **kwargs):
            try:
                liaison = signature.bind(*args, **kwargs)
            except TypeError:
                # Appel incorrect : on laisse Python lever sa propre erreur
                return fonction(*args, **kwargs)

            for rang in rangs:
                nom = noms[rang]
                if nom in liaison.arguments:  # ignoré si l'argument n'est pas fourni
                    valeur = liaison.arguments[nom]
                    if (
                        isinstance(valeur, bool)
                        or not isinstance(valeur, (int, float))
                        or valeur <= 0
                    ):
                        raise ValueError(
                            f"L'argument à l'index {rang} doit être un nombre positif."
                        )
            return fonction(*args, **kwargs)

        return controle

    return enveloppe


class Rectangle:
    @exiger_positifs(1, 2)  # base (index 1) et profondeur (index 2)
    def __init__(self, base: float, profondeur: float):
        self.base = base
        self.profondeur = profondeur

    @exiger_positifs(1)  # coefficient (index 1)
    def surface(self, coefficient: float = 1.0) -> float:
        return self.base * self.profondeur * coefficient


if __name__ == "__main__":
    plaque = Rectangle(5, 10)
    print(plaque.surface())
    try:
        plaque.surface(-1)
    except ValueError as erreur:
        print(erreur)