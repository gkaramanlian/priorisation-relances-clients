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

Au 1er décembre 2026, sur la base de la balance âgée arrêtée
au 30 novembre 2026, son portefeuille présente les caractéristiques
suivantes :

| Indicateur | Valeur |
|---|---:|
| Entreprises | 9 800 |
| Comptes clients | 12 000 |
| Pièces comptables ouvertes | 12 784 |
| Encours net | 16,18 M€ |
| Échu net | 5,56 M€ |
| Chargés de recouvrement | 4 |

Chaque mois, le responsable du recouvrement consolide manuellement
plusieurs extractions issues de différents systèmes d'information
afin d'analyser son portefeuille et d'organiser les actions de
relance de ses collaborateurs.

La capacité de traitement de l'équipe ne permet pas de relancer
l'ensemble des comptes éligibles au cours d'un même mois.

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

### Livrables

Le projet repose sur trois livrables complémentaires.

| Livrable | Objectif | Utilisateur |
|---|---|---|
| Analyse descriptive Python | Identifier les principaux enjeux financiers du portefeuille | Responsable du recouvrement |
| Balance Excel enrichie et priorisée | Organiser les relances selon cinq niveaux de priorité | Chargés de recouvrement |
| Simulateur décisionnel Power BI | Comparer les stratégies de recouvrement selon les ressources disponibles | Responsable du recouvrement |

Le modèle de priorisation repose sur trois critères :

- Le montant des créances relançables.
- L'ancienneté des retards de paiement.
- Le niveau de risque client.

La stratégie de référence est calculée en Python et restituée
dans Excel. Elle repose sur une pondération de 20 % pour le
montant, 50 % pour l'ancienneté et 30 % pour le risque client.

Le simulateur Power BI permet d'ajuster les pondérations et
les ressources disponibles afin de comparer différents scénarios
et d'identifier les comptes à traiter en priorité.

### Indicateurs clés

- Taux de couverture de l'échu relançable.
- Taux de couverture des créances relançables de plus de 90 jours.
- Taux de couverture de l'échu relançable des clients à risque élevé ou critique.

Ces indicateurs permettent d'évaluer la part des montants
couverts par les actions de relance planifiées en fonction
de la stratégie retenue et des ressources disponibles.

Ils ne constituent pas une prévision des encaissements futurs.

### Aperçu du simulateur Power BI

#### Simulation des stratégies de recouvrement

Le responsable du recouvrement peut ajuster les ressources
disponibles et les pondérations du modèle afin de mesurer
l'impact de ses décisions sur les indicateurs de couverture.

![Simulateur décisionnel](dashboard/02_simulateur_alternatif.png)

#### Plan de relance opérationnel

Les comptes sélectionnés sont présentés par ordre de priorité.
La répartition des volumes et des montants permet également
d'analyser la charge de travail des collaborateurs.

![Plan de relance](dashboard/03_plan_relance.png)

[Consulter la documentation du simulateur Power BI](dashboard/README.md)

## 2. Les données

### Sources de données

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
d'activité et les données individuelles sont fictifs.

Les fichiers sources, les exports intermédiaires et les fichiers
de configuration contenant des informations sensibles sont exclus
du dépôt GitHub.

Les notebooks, les captures d'écran et le rapport Power BI
présentent les résultats obtenus sur le portefeuille pédagogique.

Les données intégrées aux livrables font l'objet d'une vérification
préalable à leur diffusion.

Les mesures de protection des données, de pseudonymisation
et de gestion des habilitations sont présentées dans la fiche RGPD.

### Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Automatisation des traitements et développement du modèle de priorisation |
| JupyterLab | Développement, exécution et documentation des notebooks |
| Pandas / NumPy | Nettoyage, transformation, agrégation et scoring |
| Requests | Collecte de données par API et tests des routes REST |
| Matplotlib / Seaborn | Analyse descriptive et visualisation des données |
| MySQL | Stockage relationnel et interrogation des données |
| SQLAlchemy / PyMySQL | Connexion entre Python et MySQL |
| FastAPI / Uvicorn | Développement et exécution de l'API REST |
| Swagger UI | Documentation interactive et tests de l'API |
| Openpyxl | Génération et mise en forme du classeur Excel |
| Excel | Restitution opérationnelle du portefeuille priorisé |
| Power BI Desktop | Développement du simulateur décisionnel et du plan de relance |
| Power Query / M | Préparation des données et précalcul des critères de départage |
| DAX | Calcul dynamique des scores, des classements et des indicateurs de couverture |
| Git / GitHub | Gestion des versions et documentation du projet |

## 3. L'organisation du dépôt

### Arborescence

| Répertoire | Contenu |
|---|---|
| `data/raw/` | Données sources et extractions SQL |
| `data/processed/` | Données nettoyées, consolidées et priorisées |
| `notebooks/` | Notebooks Jupyter et documentation des traitements |
| `scripts/` | Scripts Python d'automatisation |
| `sql/` | Requêtes d'extraction, de création et de gestion de la base |
| `api/` | Application FastAPI et documentation associée |
| `dashboard/` | Rapport Power BI et captures d'écran |
| `docs/` | Documentation métier et technique du projet |

Les fichiers de données brutes et transformées sont exclus
du versionnement par le fichier `.gitignore`.

### Notebooks

| Notebook | Description |
|---|---|
| `01_collecte_donnees.ipynb` | Collecte des fichiers sources et des données issues de l'API publique |
| `02_extraction_sql.ipynb` | Extraction automatisée des données par SQL |
| `03_preparation_donnees.ipynb` | Diagnostic, nettoyage et consolidation des données |
| `04_modelisation_base.ipynb` | Modélisation relationnelle, stockage MySQL et protection des données |
| `05_api.ipynb` | Développement et contrôle de l'API REST |
| `06_analyse_descriptive.ipynb` | Analyse descriptive du portefeuille clients |
| `07_priorisation_relances.ipynb` | Qualification des créances, scoring et génération du livrable Excel |

### Automatisation des traitements

Deux scripts Python permettent d'automatiser la préparation
et le chargement des données.

| Script | Description |
|---|---|
| `scripts/pipeline.py` | Nettoyage, harmonisation, consolidation et contrôle des données |
| `scripts/charger_base.py` | Actualisation de la base relationnelle et contrôle des données chargées |

### Mise à disposition des données

Une API REST développée avec FastAPI permet de consulter
les données agrégées du portefeuille et de simuler les indicateurs
de couverture selon une capacité de traitement donnée.

| Méthode | Route | Description |
|---|---|---|
| GET | `/` | Présentation de l'API |
| GET | `/portefeuille` | Consultation des montants comptables |
| GET | `/calendrier/{annee}` | Consultation des jours ouvrés par mois |
| GET | `/couverture/{capacite}` | Simulation des trois indicateurs de couverture |

Les routes sont protégées par une clé API.

La consultation des indicateurs de couverture nécessite
la génération préalable du classeur Excel de priorisation
par le notebook `07_priorisation_relances.ipynb`.

Les modalités de configuration et d'utilisation sont détaillées
dans la [documentation de l'API REST](api/README.md).

### Documentation

- [Fiche de cadrage du projet](docs/fiche-projet.md)
- [Dictionnaire des données et modélisation](docs/dictionnaire_donnees.md)
- [Fiche de confidentialité et RGPD](docs/fiche_rgpd.md)
- [Documentation de l'API REST](api/README.md)
- [Journal d'utilisation de l'intelligence artificielle](docs/journal_ia.md)
- [Documentation du simulateur Power BI](dashboard/README.md)
- [Documentation technique et procédure d'installation](docs/documentation_technique.md)
- [Documentation fonctionnelle et guide utilisateur](docs/documentation_fonctionnelle.md)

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
- [x] Développement de l'API REST
- [x] Analyse descriptive du portefeuille
- [x] Construction du modèle de priorisation
- [x] Génération de la balance enrichie et priorisée
- [x] Intégration des indicateurs de couverture dans l'API
- [x] Développement du simulateur décisionnel Power BI
- [x] Création du plan de relance opérationnel
- [x] Optimisation des performances des mesures DAX
- [x] Tests fonctionnels et contrôle de cohérence des résultats
- [x] Documentation du rapport Power BI
- [x] Finalisation de la documentation technique et fonctionnelle
- [x] Rédaction du rapport professionnel
- [ ] Préparation de la soutenance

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
Certification RNCP37827BC01 — Bloc 1 du titre Développeur en intelligence artificielle