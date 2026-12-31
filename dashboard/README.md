# Simulateur de priorisation des relances clients

## 1. Objectif

Ce rapport Power BI constitue l'outil d'aide à la décision du
projet Ignévia Solutions.

Il permet au responsable du recouvrement d'adapter sa stratégie
de relance en fonction des ressources disponibles et des enjeux
financiers du portefeuille.

Le rapport comporte deux pages complémentaires.

| Page | Objectif | Utilisateur |
|---|---|---|
| Simulateur décisionnel | Comparer les stratégies de recouvrement | Responsable du recouvrement |
| Plan de relance | Identifier les comptes prioritaires et analyser la charge de travail | Équipe de recouvrement |

## 2. Sources de données

Le rapport exploite les données préparées et enrichies par
les traitements Python du projet.

| Table | Contenu |
|---|---|
| Priorisation | Comptes relançables, montants, ancienneté, scores et classement de référence |
| Calendrier | Nombre de jours ouvrés par mois entre 2026 et 2028 |
| Indicateurs | Table technique permettant la représentation des indicateurs de couverture |

La table Priorisation est issue du fichier
`data/processed/balance_priorisee.xlsx`, généré par le notebook
`07_priorisation_relances.ipynb`.

Le portefeuille étudié repose sur la balance comptable arrêtée
au 30 novembre 2026, complétée par les informations relatives
aux litiges disponibles au 1er décembre 2026 inclus.

La sélection d'un mois de simulation modifie la capacité de
traitement en fonction du nombre de jours ouvrés, sans modifier
les créances du portefeuille étudié.

## 3. Simulateur décisionnel

### Paramètres de ressources

Le responsable du recouvrement peut ajuster cinq paramètres.

| Paramètre | Description |
|---|---|
| Mois de simulation | Détermination du nombre de jours ouvrés |
| Effectif | Nombre de chargés de recouvrement disponibles |
| Productivité | Nombre de comptes traitables par jour et par chargé à temps plein |
| Absences | Nombre cumulé de jours d'absence de l'équipe |
| Disponibilité | Part du temps de travail consacrée aux relances |

La capacité mensuelle est calculée selon la formule suivante.

**Capacité = (Effectif × Jours ouvrés − Absences) × Productivité × Disponibilité**

La disponibilité est exprimée sous forme décimale dans le calcul.
Le résultat est arrondi à l'entier inférieur et ne peut pas
être négatif.

Le nombre de comptes sélectionnés est plafonné au nombre de
comptes relançables disponibles.

### Paramètres de priorisation

Le modèle repose sur trois critères pondérés.

| Critère | Pondération de référence |
|---|---:|
| Montant des créances relançables | 20 % |
| Ancienneté du retard maximal | 50 % |
| Risque client | 30 % |

Les pondérations peuvent être modifiées directement dans
le simulateur.

Un contrôle vérifie que leur somme est égale à 100 %.
Dans le cas contraire, un message d'avertissement est affiché
et les résultats de la stratégie simulée sont neutralisés.

### Classement des comptes

Le score de priorité est recalculé dynamiquement en DAX
selon les pondérations sélectionnées.

Les comptes sont classés selon quatre critères successifs.

1. Score de priorité décroissant.
2. Montant relançable décroissant.
3. Retard maximal décroissant.
4. Numéro de compte ASW croissant.

Ces règles permettent de départager les comptes présentant
un score identique et de garantir un rang unique.

Les comptes sont ensuite sélectionnés dans la limite de la
capacité mensuelle de traitement.

### Indicateurs de couverture

Trois indicateurs permettent d'évaluer les stratégies
de recouvrement.

| Indicateur | Méthode de calcul |
|---|---|
| Couverture de l'échu | Montant relançable sélectionné / Montant relançable total |
| Couverture des créances anciennes | Montant sélectionné à plus de 90 jours / Montant relançable total à plus de 90 jours |
| Couverture de l'échu à risque | Montant sélectionné à risque / Montant relançable total à risque |

Les créances à risque correspondent aux comptes présentant
un score de risque supérieur ou égal à 75.

Les écarts entre la stratégie simulée et la stratégie de
référence sont exprimés en points de pourcentage.

### Simulation de référence

Le scénario de référence utilisé pour les contrôles repose
sur les paramètres suivants.

| Paramètre | Valeur |
|---|---:|
| Mois | Décembre 2026 |
| Jours ouvrés | 22 |
| Effectif | 4 |
| Productivité journalière | 11 |
| Jours d'absence cumulés | 11 |
| Disponibilité | 80 % |
| Capacité mensuelle | 677 comptes |

![Simulateur décisionnel - Stratégie de référence](01_simulateur_reference.png)

### Simulation alternative

Une stratégie privilégiant le montant des créances est
également étudiée à capacité de traitement identique.

| Critère | Référence | Simulation alternative |
|---|---:|---:|
| Montant | 20 % | 60 % |
| Ancienneté | 50 % | 20 % |
| Risque | 30 % | 20 % |

![Simulateur décisionnel - Stratégie alternative](02_simulateur_alternatif.png)

### Comparaison des résultats

| Indicateur | Référence | Alternative | Écart |
|---|---:|---:|---:|
| Couverture de l'échu | 31,63 % | 59,53 % | +27,89 pts |
| Couverture des créances anciennes | 84,02 % | 73,98 % | -10,05 pts |
| Couverture de l'échu à risque | 42,80 % | 73,12 % | +30,33 pts |

Les écarts sont calculés avant arrondi des taux affichés.

À ressources identiques, la stratégie alternative permet
d'augmenter la couverture financière globale et celle des
créances à risque, au prix d'une diminution de la couverture
des créances anciennes.

Le responsable du recouvrement peut ainsi arbitrer entre
plusieurs objectifs selon les priorités du mois.

## 4. Plan de relance

La deuxième page traduit la stratégie retenue en un plan
de traitement opérationnel.

Les paramètres du simulateur sont synchronisés entre les
deux pages du rapport.

![Plan de relance](03_plan_relance.png)

### Synthèse opérationnelle

Quatre informations permettent de quantifier le périmètre
des actions à engager.

- Nombre de comptes à traiter.
- Montant total à relancer.
- Montant des créances à plus de 90 jours sélectionnées.
- Montant des créances à risque sélectionnées.

### Répartition de la charge de travail

Deux graphiques permettent de comparer les portefeuilles
des chargés de recouvrement selon le nombre de comptes et
les montants à traiter.

Cette représentation facilite l'identification des éventuels
déséquilibres de charge de travail.

### Liste des comptes prioritaires

Le tableau opérationnel présente les comptes sélectionnés,
classés selon leur rang de traitement.

Les utilisateurs disposent de trois filtres de recherche.

- Chargé de recouvrement.
- Numéro de compte ASW.
- Raison sociale.

Le classement global est conservé lors de l'application
de ces filtres.

### Niveaux de priorité

| Priorité | Score simulé |
|---|---|
| P1 | Supérieur ou égal à 80 |
| P2 | De 65 inclus à 80 exclu |
| P3 | De 50 inclus à 65 exclu |
| P4 | De 35 inclus à 50 exclu |
| P5 | Inférieur à 35 |

Une mise en forme conditionnelle facilite l'identification
visuelle des niveaux de priorité.

## 5. Conception technique

### Power Query

Les transformations réalisées dans Power Query comprennent
notamment le typage des données, la création de la période
mensuelle et le précalcul du rang de départage des comptes.

### DAX

Les principales mesures permettent de calculer dynamiquement :

- La capacité mensuelle de traitement.
- Le score et le rang de priorité.
- La sélection des comptes.
- Les montants couverts.
- Les taux de couverture.
- Les écarts entre les stratégies.
- Les montants et volumes par chargé de recouvrement.

Les paramètres numériques sont exploités à travers des
tables indépendantes afin de permettre les simulations
sans modifier les données sources.

### Optimisation des performances

Les premières mesures de classement dynamique entraînaient
des temps d'exécution élevés lors de la modification des
paramètres du simulateur.

L'analyseur de performances de Power BI a permis d'identifier
les requêtes DAX les plus coûteuses.

Trois optimisations ont été mises en œuvre.

- Utilisation de TOPN pour sélectionner les comptes prioritaires.
- Précalcul des critères de départage dans Power Query.
- Utilisation de RANKX avec une clé numérique de classement.

Les mesures effectuées sur les deux tableaux de contrôle
ont donné les résultats suivants.

| Visuel | Avant optimisation | Après optimisation (moyenne de quatre tests) |
|---|---:|---:|
| Tableau 1 | 8 643 ms | 177 ms |
| Tableau 2 | 8 696 ms | 111 ms |

Ces résultats correspondent aux conditions de test locales
et aux visuels utilisés pendant le développement.

La cohérence des résultats métier a été contrôlée après
optimisation.

## 6. Contrôles et validation

Une page technique masquée, intitulée Contrôles, est conservée
dans le rapport pour faciliter la maintenance et la vérification
des calculs.

Les principaux tests réalisés portent sur :

- La cohérence des scores entre Python et DAX.
- La correspondance du classement de référence.
- La concordance des indicateurs avec les résultats de l'API REST.
- Le respect de la capacité mensuelle.
- La validité des pondérations.
- La synchronisation des paramètres entre les pages.
- La conservation du classement global après filtrage.
- La cohérence des montants par chargé de recouvrement.
- Les performances des mesures dynamiques.

## 7. Limites du simulateur

Le modèle repose sur plusieurs hypothèses de gestion.

- La productivité journalière est considérée comme homogène
  entre les chargés de recouvrement.
- Le temps nécessaire au traitement d'un compte est estimé
  de manière uniforme.
- Les pondérations sont ajustables dans le simulateur.
  Les seuils de priorité sont définis dans les règles
  de gestion du modèle.
- La modification des effectifs agit sur la capacité globale
  sans réaffectation automatique des comptes.
- Le portefeuille étudié correspond à une situation comptable
  arrêtée à une date donnée.

Les montants couverts représentent les créances intégrées
au plan de relance. Ils ne constituent pas une prévision
des encaissements futurs.

## 8. Technologies utilisées

- Power BI Desktop
- Power Query (langage M)
- DAX
- Paramètres numériques
- Segments synchronisés
- Mise en forme conditionnelle
- Analyseur de performances

---

[Retour à la présentation générale du projet](../README.md)