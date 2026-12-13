# TP Python — Encapsulation et Composition

## Présentation

Ce projet contient deux exercices Python permettant de découvrir deux notions fondamentales de la programmation orientée objet (POO) : **l'encapsulation** et **la composition**.

Chaque exercice est réalisé dans un fichier Python indépendant et contient un programme principal permettant de tester le fonctionnement des classes.

## Structure du projet

```text
TP_Encapsulation_Composition/
│
├── compte_bancaire.py
├── client.py
└── README.md
```

## Exercice 1 — Classe CompteBancaire (Encapsulation)

**Fichier :** `compte_bancaire.py`

### Objectif

Créer une classe `CompteBancaire` qui protège le solde du compte grâce à l'encapsulation.

### Fonctionnalités

- Création d'un compte avec un titulaire et un solde initial.
- Dépôt d'argent avec vérification du montant.
- Retrait d'argent avec vérification du solde disponible.
- Consultation du solde avec la propriété `@property`.
- Protection du solde contre les modifications directes.

### Notions utilisées

- Attribut protégé : `_titulaire`.
- Attribut privé : `__solde`.
- Propriété `@property`.
- Encapsulation et contrôle des accès.
- Méthode spéciale `__str__`.

### Exécution

```bash
python compte_bancaire.py
```

Le programme teste les dépôts, les retraits, les montants invalides et l'impossibilité de modifier directement le solde.

## Exercice 2 — Association entre Client et CompteBancaire (Composition)

**Fichier :** `client.py`

### Objectif

Créer une relation de composition entre deux classes : `Client` et `CompteBancaire`.

Un client possède un compte bancaire créé automatiquement lors de son initialisation.

### Fonctionnalités

- Création d'un compte bancaire.
- Association du compte à un client.
- Dépôt et retrait d'argent.
- Consultation du solde.
- Affichage des informations du client et de son compte.

### Notions utilisées

- Composition entre deux classes.
- Attribut privé `__solde`.
- Méthode `get_solde()`.
- Interaction entre objets.
- Encapsulation.

### Exécution

```bash
python client.py
```

Le programme vérifie la création du compte, les dépôts, les retraits et l'affichage du solde du client.

## Tests et vérification

Les deux fichiers contiennent un bloc principal :

```python
if __name__ == "__main__":
```

Des assertions (`assert`) permettent de vérifier automatiquement les résultats attendus.

Pour exécuter les tests, lancer séparément :

```bash
python compte_bancaire.py
python client.py
```

Si toutes les vérifications réussissent, un message de confirmation s'affiche.

**Remarque :** les vérifications sont intégrées aux programmes principaux. Aucun framework de tests unitaires externe (`unittest` ou `pytest`) n'est utilisé dans cette version.

## Différence entre les deux exercices

| Critère | Exercice 1 | Exercice 2 |
|---|---|---|
| Notion principale | Encapsulation | Composition |
| Classes | CompteBancaire | Client et CompteBancaire |
| Protection du solde | `__solde` | `__solde` |
| Accès au solde | `@property` | `get_solde()` |
| Relation entre objets | Un compte bancaire | Un client possède un compte |

## Conclusion

Ces deux exercices permettent de comprendre comment protéger les données d'un objet grâce à l'encapsulation et comment organiser les relations entre objets grâce à la composition.

Ils illustrent également l'utilisation des classes, des attributs privés, des méthodes et des propriétés en Python.
