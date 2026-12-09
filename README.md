# TP 1 : Classes et Objets (Python)

Dix exercices de programmation orientée objet : attributs de classe et d'instance, encapsulation, propriétés, gestionnaires de contexte, méthodes statiques et de classe, cycle de vie des objets, surcharge d'opérateurs, `dataclasses` et décorateurs. L'héritage n'est pas utilisé dans ce TP.

## Contenu

| Exercice | Module | Test | Notion |
|---|---|---|---|
| 1. Compteur de visites | `compteur_page.py` | `test_compteur_page.py` | Attribut de classe et attribut d'instance |
| 2. Inventaire d'articles | `article.py` | `test_article.py` | Données métier, méthode pure, validation |
| 3. Carnet d'adresses | `contact.py`, `carnet.py` | `test_carnet.py` | Liste d'objets, `@property`, `__len__` |
| 4. Cercle | `cercle.py` | `test_cercle.py` | Propriété avec validation (getter et setter) |
| 5. Journal de tâches | `journal.py` | `test_journal.py` | `__enter__` et `__exit__` (`with`) |
| 6. Convertisseur de devises | `convertisseur.py` | `test_convertisseur.py` | `@staticmethod` et `@classmethod` |
| 7. Cycle de vie | `ressource.py` | `test_ressource.py` | `__del__` et garbage collector |
| 8. Vecteurs 2D | `vecteur.py` | `test_vecteur.py` | Surcharge d'opérateurs, `__eq__` et `__hash__` |
| 9. Produits | `produit.py` | `test_produit.py` | `@dataclass` et `field(default_factory=...)` |
| 10. Validation par décorateur | `validateurs.py` | `test_validateurs.py` | Décorateur paramétré, `functools.wraps` |

## Prérequis

- Python 3.8 ou plus récent
- Aucune bibliothèque externe (uniquement la bibliothèque standard)

## Exécution

Chaque module contient une petite démonstration :

```bash
python compteur_page.py
python article.py
python carnet.py
python cercle.py
python journal.py        # crée taches_demo.txt
python convertisseur.py
python ressource.py
python vecteur.py
python produit.py
python validateurs.py
```

## Tests

Tous les tests (66) :

```bash
python -m unittest -v
```

Un seul exercice :

```bash
python -m unittest -v test_cercle
```

Les tests des exercices qui écrivent des fichiers (exercice 5) utilisent des dossiers temporaires et ne laissent aucune trace.

## Corrections apportées par rapport à l'énoncé

Quelques points de l'énoncé étaient incohérents ; ils sont corrigés dans cette solution.

1. **Exercice 1** : l'énoncé incrémente le total global aussi à la création d'une page, ce qui donnerait un total de 5 et non de 3 dans l'exemple (2 créations + 3 visites). Ici, seules les visites comptent, ce qui correspond aux sorties annoncées (`Total global: 3`).
2. **Exercice 5** : après la sortie du `with`, le fichier est remis à `None`. Ainsi, appeler `noter()` en dehors du bloc lève bien `RuntimeError`, au lieu d'une erreur obscure sur un fichier fermé.
3. **Exercice 8** : `__hash__` est ajouté, car redéfinir `__eq__` rend sinon l'objet non hachable (donc inutilisable dans un `set` ou comme clé de dictionnaire). Les opérateurs renvoient `NotImplemented` pour un opérande invalide, ce qui produit une `TypeError` claire.
4. **Exercice 10** : dans l'énoncé, `@valider_positif(1, 2)` sur `aire(self, facteur)` ne valide pas la largeur et la hauteur (seul `facteur` existe comme argument de la méthode). Ici, le décorateur est appliqué au constructeur (`base` et `profondeur`, index 1 et 2) et à `surface` (`coefficient`, index 1). Il fonctionne aussi quand l'argument est passé par nom et refuse les booléens.
5. **Exercice 2** : `89.99 * 10` est un nombre flottant ; selon le calcul, le résultat peut s'afficher avec une infime erreur d'arrondi. Les tests utilisent `assertAlmostEqual`.

## Correspondance des noms avec l'énoncé

Les noms de classes et de fichiers sont ceux de l'énoncé. Les attributs, méthodes et paramètres ont été renommés.

| Exercice | Énoncé | Solution |
|---|---|---|
| 1 | `total_visites` | `cumul_global` |
| 1 | `nom_page`, `visites` | `titre_page`, `nb_visites` |
| 1 | `ajouter_visite()`, `afficher_statistiques()` | `enregistrer_visite()`, `resume()` |
| 2 | `reference`, `designation` | `code`, `libelle` |
| 2 | `prix_ht`, `stock` | `tarif_ht`, `quantite_en_stock` |
| 2 | `valeur_stock()`, `ajouter_stock(quantite)` | `valeur_du_stock()`, `reapprovisionner(unites)` |
| 3 | `nom`, `telephone`, `email` | `nom_complet`, `numero`, `courriel` |
| 3 | `initiale` | `premiere_lettre` |
| 3 | `contacts`, `ajouter()`, `chercher()` | `fiches`, `inscrire()`, `rechercher()` |
| 4 | `rayon` | `mesure_rayon` |
| 4 | `aire()`, `perimetre()` | `calculer_aire()`, `calculer_perimetre()` |
| 5 | `nom_fichier`, `fichier` | `chemin`, `flux` |
| 5 | `ajouter_tache()` | `noter()` |
| 6 | `taux_eur_dh` | `cours_eur_dh` |
| 6 | `vers_dh()`, `changer_taux()`, `depuis_dh()` | `euros_en_dh()`, `definir_cours()`, `dh_en_euros()` |
| 7 | `nom`, `utiliser()` | `libelle`, `exploiter()` |
| 8 | `x`, `y` | `abscisse`, `ordonnee` |
| 9 | `nom`, `prix`, `quantite`, `tags` | `intitule`, `tarif`, `exemplaires`, `etiquettes` |
| 9 | `valeur_totale()` | `montant_total()` |
| 10 | `valider_positif` | `exiger_positifs` |
| 10 | `largeur`, `hauteur`, `aire()` | `base`, `profondeur`, `surface()` |

Les méthodes spéciales de Python (`__init__`, `__str__`, `__repr__`, `__enter__`, `__exit__`, `__del__`, `__add__`, etc.) gardent évidemment leur nom.

## Structure du projet

```
.
├── README.md
├── compteur_page.py     ├── test_compteur_page.py
├── article.py           ├── test_article.py
├── contact.py
├── carnet.py            ├── test_carnet.py
├── cercle.py            ├── test_cercle.py
├── journal.py           ├── test_journal.py
├── convertisseur.py     ├── test_convertisseur.py
├── ressource.py         ├── test_ressource.py
├── vecteur.py           ├── test_vecteur.py
├── produit.py           ├── test_produit.py
└── validateurs.py       └── test_validateurs.py
```
