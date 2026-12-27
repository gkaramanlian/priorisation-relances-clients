# Fiche projet – Optimisation du recouvrement client

**Entreprise :** Ignévia Solutions (entreprise fictive)  
**Domaine :** Finance – Credit & Collection  
**Auteur :** Garbis Karamanlian  
**Date de référence :** 1er décembre 2026  

---

## 1. Contexte de l'entreprise

Ignévia Solutions est une entreprise spécialisée dans la prévention
et la maintenance des équipements de sécurité incendie auprès d'une
clientèle composée d'entreprises privées et d'organismes publics
répartis sur le territoire français.

Son activité repose principalement sur des contrats de maintenance
récurrents, dont 85 % font l'objet d'une facturation annuelle en début
de période contractuelle. Les prestations sont ensuite réalisées tout
au long de l'année par les équipes techniques.

Les délais de paiement contractuels varient entre 15, 30 et 60 jours.

Au 1er décembre 2026, la balance clients présente les caractéristiques
suivantes :

- 12 000 comptes clients.
- 12 784 pièces comptables ouvertes.
- 16,18 millions d'euros d'encours net.
- 5,56 millions d'euros de créances échues nettes.

## 2. Expression du besoin métier

Chaque début de mois, le responsable du recouvrement extrait et
consolide manuellement plusieurs fichiers provenant des différents
systèmes d'information de l'entreprise.

Cette préparation lui permet d'analyser les encours clients,
d'identifier les créances nécessitant une intervention et de répartir
les actions de relance entre ses quatre collaborateurs.

La multiplicité des sources, l'hétérogénéité des données et la
capacité limitée de traitement de l'équipe rendent cette opération
chronophage et complexifient les arbitrages.

Le responsable souhaite disposer d'une solution automatisée lui
permettant de fiabiliser ses données, de prioriser les actions de
recouvrement et d'évaluer différentes stratégies en fonction des
ressources disponibles.

## 3. Problématique

**Comment automatiser la consolidation et la qualification des
encours clients pour permettre au responsable du recouvrement de
prioriser les relances et d'adapter sa stratégie aux ressources
disponibles ?**

## 4. Utilisateurs et décisions attendues

### Responsable du recouvrement

- Analyser la situation globale du portefeuille.
- Identifier les principaux enjeux financiers.
- Définir les critères de priorisation.
- Simuler différentes stratégies de recouvrement.
- Adapter la charge de travail aux ressources disponibles.
- Répartir les comptes entre les collaborateurs.

### Chargés de recouvrement

- Identifier les comptes à traiter en priorité.
- Consulter les factures restant à régler.
- Identifier les éventuels litiges.
- Comprendre les motifs de priorisation.
- Adapter les actions de relance au profil du client.

## 5. Sources de données

| Source | Format | Fréquence | Utilisation |
|---|---|---|---|
| Balance âgée | Excel | Mensuelle | Analyse des encours et des échéances |
| Portefeuilles clients | Excel | Mensuelle | Qualification commerciale et contractuelle |
| Suivi des litiges | Excel | Mensuelle | Identification des créances contestées |
| Référentiel du secteur public | Excel | Mensuelle | Identification des clients publics |
| Informations financières | Excel | Mensuelle | Identification des risques juridiques |
| Credit Score | CSV | Mensuelle | Évaluation du risque de solvabilité |
| Historique des paiements | CSV | Mensuelle | Analyse du comportement de paiement sur 36 mois |
| API Jours fériés | JSON | Mensuelle | Calcul des jours ouvrés et de la capacité de traitement |

API gouvernementale utilisée :
https://calendrier.api.gouv.fr/jours-feries/metropole.json

## 6. Indicateurs clés de performance

### KPI 1 – Taux de couverture de l'échu relançable

**Calcul :** Montant échu relançable des comptes sélectionnés /
Montant échu relançable total.

**Décision associée :** Déterminer la part de l'enjeu financier
couverte par les actions de relance envisagées.

### KPI 2 – Taux de couverture des créances anciennes

**Calcul :** Montant des créances positives hors litiges de plus de
90 jours des comptes sélectionnés / Montant total des créances
positives hors litiges de plus de 90 jours éligibles.

**Décision associée :** Déterminer s'il convient de renforcer la
priorisation des créances anciennes.

### KPI 3 – Taux de couverture de l'échu à risque

**Calcul :** Montant échu relançable des clients à risque élevé
sélectionnés / Montant échu relançable total des clients à risque élevé.

**Décision associée :** Ajuster la stratégie de relance en fonction
de l'exposition au risque de non-paiement.

## 7. Livrables attendus

### Analyse descriptive du portefeuille

Une analyse statistique permettant de comprendre la composition du
portefeuille, la distribution des créances, leur ancienneté, les
litiges et les comportements de paiement.

### Balance clients enrichie

Un fichier Excel consolidé et automatisé comprenant notamment :

- Les informations comptables et commerciales.
- Les montants réellement relançables selon les règles définies.
- Les indicateurs de risque.
- Le comportement historique de paiement.
- Un niveau de priorité allant de P1 à P5.
- Le motif de priorisation.
- L'action de recouvrement recommandée.

### Tableau de bord décisionnel Power BI

Un outil interactif permettant de visualiser les indicateurs du
portefeuille et de simuler différentes stratégies de recouvrement
en fonction des paramètres suivants :

- Nombre de collaborateurs disponibles.
- Nombre de jours ouvrés.
- Capacité quotidienne de traitement.
- Absences des collaborateurs.
- Pondération des critères de priorisation.

### Infrastructure de données

- Scripts automatisés de collecte et de transformation.
- Base de données relationnelle MySQL.
- API REST permettant la mise à disposition des données.
- Documentation technique et fonctionnelle.

## 8. Périmètre et limites

L'étude repose sur une photographie du portefeuille au
1er décembre 2026, enrichie d'indicateurs historiques de paiement.

La capacité de traitement est estimée initialement à dix comptes
par collaborateur et par jour ouvré. Cette hypothèse est paramétrable.

Les simulations permettent de mesurer les montants ciblés par les
actions de relance et leur taux de couverture. Elles ne constituent
pas une prédiction des encaissements futurs.

## 9. Confidentialité et origine des données

Ce projet s'appuie sur une problématique métier réelle et sur des
structures de données issues d'extractions fournies par une entreprise
du secteur des services B2B.

Pour des raisons de confidentialité, l'identité de l'entreprise,
son secteur d'activité et les données individuelles ont été remplacés
par des éléments fictifs en amont du projet.

Cette démarche permet de conserver la logique métier, les structures
des fichiers et les relations entre les différentes sources, tout en
préservant la confidentialité des informations d'origine.

Les données issues de l'API gouvernementale des jours fériés sont
publiques et n'ont fait l'objet d'aucune modification.