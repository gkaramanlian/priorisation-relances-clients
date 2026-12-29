# Ignévia Solutions — Priorisation des relances clients

Automatisation de la collecte, de la consolidation et de l'analyse
des données de recouvrement afin d'optimiser la priorisation des
relances clients en fonction des ressources disponibles.

## 1. Le problème

### Contexte

Ignévia Solutions est une entreprise fictive spécialisée dans la
prévention et la maintenance des équipements de sécurité incendie
auprès d'entreprises privées et d'organismes publics.

Son activité repose principalement sur des contrats de maintenance
récurrents, majoritairement facturés annuellement en début de période.

Au 1er décembre 2026, son portefeuille présente les caractéristiques
suivantes :

| Indicateur | Valeur |
|---|---:|
| Comptes clients | 12 000 |
| Pièces comptables ouvertes | 12 784 |
| Encours net | 16,18 M€ |
| Échu net | 5,56 M€ |
| Chargés de recouvrement | 4 |

Chaque mois, le responsable du recouvrement consolide manuellement
plusieurs extractions issues de différents systèmes d'information
afin d'analyser son portefeuille et de répartir les actions de
relance entre ses collaborateurs.

### Problématique

**Comment automatiser la consolidation et la qualification des
encours clients pour permettre au responsable du recouvrement de
prioriser les relances et d'adapter sa stratégie aux ressources
disponibles ?**

### Utilisateurs

- **Responsable du recouvrement** : pilotage de la performance,
  simulation des stratégies et répartition de la charge de travail.
- **Chargés de recouvrement** : identification des comptes prioritaires
  et des actions à engager.

### Indicateurs clés

- Taux de couverture de l'échu relançable.
- Taux de couverture des créances de plus de 90 jours.
- Taux de couverture de l'échu des clients à risque élevé.

## 2. Les données

| Source | Format | Utilisation |
|---|---|---|
| Balance âgée | Excel | Encours, échéances et pièces comptables |
| Portefeuilles clients | Excel | Qualification commerciale et contractuelle |
| Suivi des litiges | Excel | Identification des créances contestées |
| Référentiel du secteur public | Excel | Identification des clients publics |
| Informations financières | Excel | Identification des risques juridiques |
| Credit Score | CSV | Évaluation du risque de solvabilité |
| Historique des paiements | CSV | Analyse du comportement de paiement sur 36 mois |
| API Jours fériés | JSON | Calcul des jours ouvrés et de la capacité de traitement |

Source publique : [API Jours fériés du gouvernement français](https://calendrier.api.gouv.fr/jours-feries/metropole.json).

### Confidentialité

Le projet s'appuie sur une problématique métier réelle et sur des
structures de données issues d'extractions professionnelles.

Pour des raisons de confidentialité, l'entreprise, son secteur
d'activité et les données individuelles ont été remplacés par des
éléments fictifs en amont du projet.

### Technologies prévues

| Technologie | Utilisation |
|---|---|
| Python | Automatisation des traitements |
| Pandas / NumPy | Nettoyage, transformation et agrégation |
| Matplotlib / Seaborn | Analyse exploratoire et visualisation |
| MySQL | Stockage et interrogation des données |
| FastAPI | Mise à disposition des données par API REST |
| Power BI / DAX | Pilotage et simulation des stratégies |
| Excel | Restitution opérationnelle |
| Git / GitHub | Gestion des versions et documentation |

## 3. L'organisation du dépôt

- `data/raw/` : les données brutes, telles que reçues, jamais modifiées
- `data/processed/` : les données nettoyées, prêtes pour l'analyse
- `notebooks/` : les notebooks Jupyter d'exploration et d'analyse
- `scripts/` : les scripts Python du projet
- `sql/` : les requêtes SQL
- `api/` : l'API du projet
- `dashboard/` : le rapport Power BI et ses captures d'écran
- `docs/` : la fiche projet et les documents du projet

Les fichiers de données brutes et transformées sont exclus du
versionnement par le fichier `.gitignore`.

### Documentation

- [Fiche de cadrage du projet](docs/fiche-projet.md)

## 4. L'avancement

- [x] Choix du sujet et définition du besoin métier
- [x] Création de l'arborescence et publication du dépôt GitHub
- [x] Rédaction de la fiche de cadrage
- [x] Rédaction du README initial
- [x] Collecte automatisée des fichiers sources
- [x] Collecte de données par API
- [x] Extraction des données par SQL
- [x] Exploration et diagnostic de qualité des données
- [x] Nettoyage et transformation des données
- [x] Agrégation et consolidation des données
- [x] Automatisation du pipeline de préparation des données
- [x] Modélisation et création de la base MySQL
- [x] Automatisation du chargement et contrôle de l'intégrité des données
- [x] Création du dictionnaire de données
- [x] Mise en œuvre de mesures de protection des données et de gestion des accès
- [x] Rédaction de la fiche RGPD
- [ ] Analyse descriptive du portefeuille
- [ ] Construction du modèle de priorisation
- [x] Développement de l'API REST
- [ ] Intégration des indicateurs de couverture dans l'API
- [ ] Génération de la balance enrichie et priorisée
- [ ] Création du tableau de bord Power BI
- [ ] Documentation technique et fonctionnelle
- [ ] Rapport professionnel et soutenance

## 5. Utilisation de l'intelligence artificielle

L'intelligence artificielle générative est utilisée comme outil
d'assistance au cadrage, au développement et à la documentation
du projet.

Les propositions sont analysées, vérifiées et adaptées en fonction
des besoins métier et des contraintes techniques du projet.

Les principales utilisations, les propositions retenues et les
choix écartés sont documentés dans le journal d'utilisation de l'IA.

- [Consulter le journal IA](docs/journal_ia.md)

---

**Garbis Karamanlian**  
Formation Data Analyst & IA — DataSuits  
Certification RNCP37827BC01 — Développeur en intelligence artificielle