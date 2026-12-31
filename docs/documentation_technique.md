# Ignévia Solutions — Documentation technique

Ce guide décrit l’installation locale et l’actualisation du portefeuille de recouvrement. Le cas de référence utilise la balance arrêtée au 30 novembre 2026 et les actions sur les litiges enregistrées jusqu’au 1er décembre inclus.

**Pour consulter les résultats sans les sources**, ouvrir les sorties enregistrées des notebooks et les [captures du simulateur](../dashboard/README.md). La reconstruction complète nécessite les neuf fichiers d’entrée exclus du dépôt, un serveur MySQL local et un accès à l’API publique des jours fériés.

## 1. Architecture

| Étape | Traitement | Sortie |
|---|---|---|
| Collecte | Le notebook 01 lit les fichiers Excel et CSV et calcule les jours ouvrés | Base intermédiaire `ignevia_recouvrement` |
| Extraction | Le notebook 02 exécute les requêtes SQL 02 à 09 | Dix exports `data/raw/sql_*.csv` |
| Préparation | Le notebook 03 et le script de préparation rapprochent les sources | `data/processed/balance_enrichie.csv` et `calendrier.csv` |
| Stockage | Le notebook 04 crée les tables et contrôle les imports | Six tables dans `ignevia_pilotage` |
| Analyse | Les notebooks 06 et 07 interrogent la base de pilotage | Analyse descriptive et `data/processed/balance_priorisee.xlsx` |
| Diffusion | Le notebook 05 teste l’API locale. Power BI permet de simuler les relances | Réponses JSON et plan de relance interactif |

La balance conserve une ligne par pièce comptable. Le classement regroupe les factures éligibles par compte ASW. Un compte peut ainsi représenter plusieurs factures tout en consommant une seule unité de capacité.

## 2. Préparer l’environnement

Utiliser Python dans un environnement dédié, JupyterLab ou Jupyter Notebook, MySQL Server 8 et un client SQL tel que MySQL Workbench. Power BI Desktop sert à modifier et à actualiser le rapport.

Dans Anaconda Prompt, depuis la racine du dépôt, installer les dépendances et ouvrir JupyterLab.

```bash
python -m pip install -r requirements.txt
python -m jupyter lab
```

Ouvrir les notebooks depuis le dossier `notebooks/`. Les chemins relatifs supposent que le noyau travaille dans ce dossier. En cas de doute, vérifier le résultat de `%pwd`.

### Fichiers à placer dans data/raw/

| Source | Nom attendu par le notebook 01 |
|---|---|
| Balance | `Aging 01 12 2026.xlsx` |
| Portefeuilles | `Portfolio AD.xlsx`, `Portfolio R.xlsx`, `Portfolio R - comptes manquants.xlsx` |
| Litiges | `Suivi_Litiges_Factures.xlsx` |
| Secteur public | `Public.xlsx` |
| Informations financières | `Creditsafe - simulation.xlsx` |
| Solvabilité | `Score-simulation.csv` |
| Historique des paiements | `FD32-simulation.csv` |

Conserver les noms de feuilles et les en-têtes attendus. Le notebook 01 interroge également l’[API des jours fériés](https://calendrier.api.gouv.fr/jours-feries/metropole.json). Le calendrier de démonstration couvre 2026 à 2028.

### Accès MySQL et variables locales

Le projet utilise MySQL sur `localhost`, port `3306`. Exécuter [01_creation_base.sql](../sql/01_creation_base.sql) dans MySQL Workbench avant la première connexion du notebook 01. Utiliser des bases dédiées au projet. La collecte remplace les tables intermédiaires.

Le fichier `.env` se trouve à la racine du dépôt. Le notebook 01 demande les identifiants de chargement si ce fichier est absent. Si le fichier existe déjà, vérifier les variables manuellement.

| Variable | Mise en place |
|---|---|
| `MYSQL_UTILISATEUR`, `MYSQL_MOT_DE_PASSE` | Compte autorisé à créer et alimenter les bases du projet |
| `MYSQL_ANALYSTE_UTILISATEUR`, `MYSQL_ANALYSTE_MOT_DE_PASSE` | Compte de lecture créé à l’étape 4 ci-dessous |
| `SEL_RGPD` | Secret local généré par le notebook 04 pour la démonstration de pseudonymisation |
| `API_CLE` | Clé générée par le notebook 05 si elle est absente |

Ne pas publier le fichier `.env`, les mots de passe générés ou les journaux. Contrôler aussi les sorties des notebooks, les captures et les données embarquées dans le fichier Power BI avant diffusion.

## 3. Première exécution

**Ordre conseillé pour un test complet : 01 → 02 → 03 → 04 → 06 → 07 → 05.** La route de couverture du notebook 05 utilise le classeur produit par le notebook 07.

1. [Collecte](../notebooks/01_collecte_donnees.ipynb) — vérifier la lecture des neuf fichiers, la réponse de l’API publique et la présence des tables intermédiaires.
2. [Extraction SQL](../notebooks/02_extraction_sql.ipynb) — produire les exports SQL et contrôler les volumes. Les trois portefeuilles sont exportés séparément.
3. [Préparation](../notebooks/03_preparation_donnees.ipynb) — examiner les anomalies, puis vérifier les contrôles du [pipeline](../scripts/pipeline.py). Le script vérifie notamment l’unicité des pièces et la conservation des montants par pièce.
4. [Modélisation](../notebooks/04_modelisation_base.ipynb) — le notebook utilise [creer_tables.sql](../sql/creer_tables.sql). Réserver le chargement initial de la section 3.8 aux tables vides. Une fois la base créée, avant le test du profil analyste, exécuter une seule fois [gestion_habilitations.sql](../sql/gestion_habilitations.sql) avec un compte habilité. Reporter le nom `analyste_ignevia` et le mot de passe généré dans les deux variables analyste du fichier `.env`. Recharger les variables avant le test. Vérifier que la lecture fonctionne et que MySQL refuse la suppression.
5. [Analyse descriptive](../notebooks/06_analyse_descriptive.ipynb) — contrôler les agrégats et les graphiques du portefeuille.
6. [Priorisation](../notebooks/07_priorisation_relances.ipynb) — fermer le classeur Excel avant sa génération. Contrôler le classement et la présence de la feuille `Priorisation`.
7. [Contrôle de l’API](../notebooks/05_api.ipynb) — lancer le serveur avec `demarrer()`, exécuter les appels de contrôle, puis utiliser `arreter()`. Pour consulter [Swagger UI](http://127.0.0.1:8000/docs), laisser le serveur actif et fournir la clé via l’interface d’autorisation.

Les routes portefeuille et calendrier interrogent MySQL. La route de couverture lit le classeur Excel à chaque appel. Une base actualisée avec un classeur ancien peut donc produire des résultats incohérents entre les routes.

## 4. Actualisation mensuelle

Conserver une copie de la situation précédente si un historique est nécessaire. Le traitement de pilotage remplace la situation courante.

1. Préparer les nouvelles sources et adapter les chemins datés du notebook 01. Vérifier la période comptable et la plage de dates du calendrier.
2. Relancer les notebooks 01 et 02. Vérifier que les exports SQL du mois ont tous été renouvelés.
3. Depuis une cellule Jupyter dont le dossier de travail est `notebooks/`, exécuter le traitement de préparation. Contrôler le journal avant de poursuivre.

```python
%run ../scripts/pipeline.py
```

4. Après validation, lancer le [chargement transactionnel](../scripts/charger_base.py) depuis le même dossier. Cette étape supprime les anciennes lignes des six tables de pilotage, recharge les données et contrôle les résultats dans une même transaction. En cas d’erreur, examiner le journal avant toute nouvelle tentative.

```python
%run ../scripts/charger_base.py
```

5. Relancer les notebooks 06 et 07. Vérifier la date de génération du classeur, puis rejouer les contrôles du notebook 05.
6. Dans Power BI Desktop, vérifier les sources des requêtes `Priorisation` et `Calendrier` dans Power Query. Adapter les chemins locaux si le dossier a changé. Actualiser le rapport et mettre à jour la date affichée sur les deux bandeaux. Le mois choisi dans le simulateur modifie la capacité de traitement, sans changer la date des créances.

## 5. Contrôles de référence

Ces résultats concernent le portefeuille de démonstration. Pour un autre mois, rapprocher les résultats des nouvelles sources.

| Contrôle | Résultat attendu |
|---|---:|
| Comptes clients | 12 000 |
| Pièces ouvertes | 12 784 |
| Encours net | 16 179 531,24 € |
| Échu net | 5 562 506,01 € |
| Factures relançables | 2 875 |
| Comptes relançables | 2 804 |
| Échu relançable | 4 287 444,62 € |

Pour comparer Python, FastAPI et Power BI, choisir décembre 2026, 4 chargés, 11 comptes par jour et par chargé, 11 jours d’absence cumulés et 80 % de disponibilité. Conserver les pondérations de 20 % pour le montant, 50 % pour l’ancienneté et 30 % pour le risque. Effacer les filtres locaux du plan de relance.

| Appel API | Échu | Plus de 90 jours | À risque |
|---|---:|---:|---:|
| `GET /couverture/677` | 31,63 % | 84,02 % | 42,80 % |
| `GET /couverture/2804` | 100 % | 100 % | 100 % |

Le premier scénario sélectionne 224 comptes P1 et 453 comptes P2. Le second contrôle la couverture intégrale. L’API accepte une capacité comprise entre 1 et le nombre de comptes du classeur. Les pondérations personnalisées sont réservées au simulateur Power BI.

## 6. Diagnostic rapide

| Symptôme | Vérification |
|---|---|
| Fichier introuvable | Vérifier le dossier de travail, le nom du fichier et l’étape qui le produit. |
| Clé primaire dupliquée au chargement | Vérifier si les tables sont déjà alimentées. Sur une base existante, suivre la procédure d’actualisation. |
| Réponse HTTP 401 | Contrôler la variable `API_CLE` et l’en-tête `X-API-Key`. Redémarrer le serveur après changement de clé. |
| Réponse HTTP 503 sur la couverture | Vérifier la présence de `data/processed/balance_priorisee.xlsx` et la réussite du notebook 07. |
| Écart entre Power BI et l’API | Contrôler le classeur utilisé, les filtres, la capacité et les pondérations de référence. |

## Documentation associée

- [Dictionnaire des données et modèles](dictionnaire_donnees.md)
- [Confidentialité et RGPD](fiche_rgpd.md)
- [API REST](../api/README.md)
- [Simulateur Power BI](../dashboard/README.md)
- [Présentation générale](../README.md)
