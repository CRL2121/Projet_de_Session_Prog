# Conception de la solution

Remplacez les indications entre crochets par les informations connues. Si un choix reste à faire, indiquez-le.

## 1. Résultats attendus

*But : préciser les livrables du projet, leur format et leur utilité.*

| Résultat ou livrable | Description et format | Objectif auquel il répond |
| --- | --- | --- |
| [Nom du résultat] | [Description, format ou « à préciser »] | [Objectif concerné] |

## 2. Flux de traitement

*But : décrire les principales étapes, des données d’entrée aux résultats.*

Vous pouvez aussi ajouter un schéma Mermaid pour illustrer le flux de traitement.

| Étape | Données d’entrée | Traitement prévu | Résultat |
| --- | --- | --- |

| Lire le fichier | [Données utilisées] | [Opération prévue] | [Donnée ou livrable produit] |
| Convertir les virgules en points pour pouvoir convertir en float | [Données utilisées] | [Opération prévue] | [Donnée ou livrable produit] |
| Choisir une colonne du CSV (indicateur à afficher sur le graphique Y) | [Données utilisées] | [Opération prévue] | [Donnée ou livrable produit] |
| Choisir date-heure pour les X | [Données utilisées] | [Opération prévue] | [Donnée ou livrable produit] |
| Filtrer les données par date à l'étude | [Données utilisées] | start_date = / end_date = | [Donnée ou livrable produit] |
| Conserver les lignes du tableau qui sont dans l'intervalle de dates | [Données utilisées] | mask = (df['Date'] >= start_date) & (df['Date'] <= end_date) | [Donnée ou livrable produit] |
| Filtrer le tableau avec le masque | [Données utilisées] | df_filtered = df.loc[mask] | [Donnée ou livrable produit] |


| Calculer le nombre total de lignes filtrées pour l'indicateur choisi | [Données utilisées] | [Opération prévue] | [Donnée ou livrable produit] |
| Calculer le nombre de ligne avec des valeurs manquantes | [Données utilisées] | [Opération prévue] | [Donnée ou livrable produit] |
| [Étape] | [Données utilisées] | [Opération prévue] | [Donnée ou livrable produit] |

Afficher les résultats 
| Créer un graphique | [Données utilisées] | [Opération prévue] | [Donnée ou livrable produit] |
| Afficher le graphique | [Données utilisées] | [Opération prévue] | [Donnée ou livrable produit] |

Calculer des tendances
| [Étape] | [Données utilisées] | [Opération prévue] | [Donnée ou livrable produit] |
| [Étape] | [Données utilisées] | [Opération prévue] | [Donnée ou livrable produit] |
| [Étape] | [Données utilisées] | [Opération prévue] | [Donnée ou livrable produit] |

## 3. Tests et vérifications

*But : prévoir comment vérifier que les traitements fonctionnent et que les résultats sont cohérents.*

| Élément à vérifier | Vérification prévue | Résultat attendu |
| --- | --- | --- |
| [Données, CRS, géométries ou résultat] | [Comment vérifier] | [Résultat attendu] |
