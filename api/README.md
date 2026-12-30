# API Ignévia Solutions — Recouvrement clients

## 1. Présentation

Cette API REST permet de consulter les données agrégées
du portefeuille clients et de simuler les indicateurs
de couverture des relances.

Elle est développée avec FastAPI et exploite deux sources
de données complémentaires :

- La base relationnelle MySQL `ignevia_pilotage`.
- Le classeur Excel `balance_priorisee.xlsx`, généré par
  le modèle de priorisation.

Les données sont accessibles en lecture seule et les réponses
sont retournées au format JSON.

## 2. Prérequis

### Environnement

- Python
- JupyterLab
- MySQL

### Bibliothèques Python

- FastAPI
- Uvicorn
- SQLAlchemy
- PyMySQL
- python-dotenv
- Requests
- Pandas
- Openpyxl

Les bibliothèques nécessaires peuvent être installées
depuis une cellule Jupyter.

```python
%pip install fastapi uvicorn sqlalchemy pymysql python-dotenv requests pandas openpyxl
```

### Données nécessaires

La base de données `ignevia_pilotage` doit être créée et alimentée
au préalable à partir du notebook `04_modelisation_base.ipynb`.

La consultation des indicateurs de couverture nécessite également
la génération préalable du fichier `data/processed/balance_priorisee.xlsx`
à partir du notebook `07_priorisation_relances.ipynb`.

## 3. Configuration

Les informations de connexion et la clé API sont enregistrées
dans le fichier `.env` situé à la racine du projet.

| Variable | Description |
|---|---|
| `MYSQL_ANALYSTE_UTILISATEUR` | Identifiant du compte MySQL en lecture seule |
| `MYSQL_ANALYSTE_MOT_DE_PASSE` | Mot de passe du compte analyste |
| `API_CLE` | Clé d'authentification de l'API |

La clé API est générée automatiquement lors de la première
exécution du notebook si elle est absente.

Le fichier `.env` est exclu du dépôt GitHub afin de préserver
la confidentialité des informations de connexion.

## 4. Démarrage du serveur

Ouvrir le notebook `notebooks/05_api.ipynb` et exécuter
les cellules de configuration jusqu'à l'appel de la fonction
`demarrer()`.

```python
from serveur import demarrer, arreter, ADRESSE

demarrer()
```

Le serveur Uvicorn est exécuté localement en arrière-plan.

| Ressource | Adresse |
|---|---|
| API | http://127.0.0.1:8000 |
| Documentation Swagger UI | http://127.0.0.1:8000/docs |

Après chaque modification du fichier `main.py`, la fonction
`demarrer()` doit être exécutée à nouveau afin de prendre
en compte les modifications.

Pour arrêter le serveur, exécuter la commande suivante.

```python
arreter()
```

## 5. Authentification

Chaque requête vers les routes de consultation doit contenir
une clé API valide dans l'en-tête HTTP `X-API-Key`.

Depuis Swagger UI, le bouton **Authorize** permet de renseigner
la clé d'authentification.

Une requête sans clé ou avec une clé incorrecte entraîne
un refus d'accès avec le code HTTP 401.

### Exemple d'appel depuis Python

```python
import os
import requests
from dotenv import load_dotenv

# Chargement des variables d'environnement depuis le dossier notebooks
load_dotenv("../.env")

# Configuration de l'en-tête d'authentification
entetes = {"X-API-Key": os.getenv("API_CLE")}

# Consultation du portefeuille
reponse = requests.get(
    "http://127.0.0.1:8000/portefeuille",
    headers=entetes,
    timeout=10
)

# Affichage de la réponse
print(reponse.json())
```

## 6. Routes disponibles

| Méthode | Route | Paramètre | Description |
|---|---|---|---|
| GET | `/` | Aucun | Présentation de l'API |
| GET | `/portefeuille` | Aucun | Consultation des montants comptables |
| GET | `/calendrier/{annee}` | Année entière | Consultation des jours ouvrés par mois |
| GET | `/couverture/{capacite}` | Nombre de comptes à traiter | Simulation des indicateurs de couverture |

### 6.1. Accueil

```http
GET /
```

Cette route retourne un message de bienvenue ainsi que
la version de l'API.

### 6.2. Consultation du portefeuille

```http
GET /portefeuille
```

Cette route interroge la table `creances` de la base MySQL
afin de restituer les principaux montants comptables
de la balance âgée.

Exemple de réponse :

```json
{
    "nombre_pieces": 12784,
    "encours_net": 16179531.24,
    "non_echu_net": 10617025.23,
    "echu_net": 5562506.01
}
```

### 6.3. Consultation du calendrier

```http
GET /calendrier/2027
```

Cette route interroge la table `calendrier` et retourne
le nombre de jours ouvrés pour chacun des douze mois
de l'année sélectionnée.

Le calendrier disponible couvre les années 2026 à 2028.

Extrait de la réponse :

```json
[
    {
        "annee": 2027,
        "mois": 1,
        "nombre_jours_ouvres": 20
    },
    {
        "annee": 2027,
        "mois": 2,
        "nombre_jours_ouvres": 20
    }
]
```

### 6.4. Simulation des indicateurs de couverture

```http
GET /couverture/677
```

Cette route permet de simuler le traitement des 677 premiers
comptes du classement de référence.

Les données sont extraites de la feuille `Priorisation`
du classeur `balance_priorisee.xlsx`.

Les comptes sont sélectionnés selon leur rang de priorité
croissant.

La stratégie de référence repose sur les pondérations suivantes :

| Critère | Pondération |
|---|---:|
| Montant relançable | 20 % |
| Ancienneté | 50 % |
| Risque client | 30 % |

Trois indicateurs sont calculés.

| Indicateur | Méthode de calcul |
|---|---|
| Couverture de l'échu relançable | Montant relançable sélectionné / Montant relançable total |
| Couverture des créances anciennes | Montant relançable supérieur à 90 jours sélectionné / Montant relançable supérieur à 90 jours total |
| Couverture de l'échu à risque | Montant relançable à risque sélectionné / Montant relançable à risque total |

Les résultats sont exprimés en pourcentage.

Exemple de réponse :

```json
{
    "comptes_selectionnes": 677,
    "couverture_echu_pct": 31.63,
    "couverture_ancien_pct": 84.02,
    "couverture_risque_pct": 42.8
}
```

Ces résultats correspondent à la balance arrêtée
au 30 novembre 2026.

La capacité demandée doit être comprise entre 1 et le nombre
total de comptes relançables, soit 2 804 comptes pour
la période étudiée.

Les indicateurs mesurent les montants couverts par les actions
de relance planifiées et ne constituent pas une prévision
des encaissements futurs.

## 7. Codes de réponse HTTP

| Code | Signification |
|---|---|
| 200 | Requête réussie |
| 401 | Clé API absente ou incorrecte |
| 404 | Ressource inexistante |
| 422 | Paramètre invalide ou capacité hors limites |
| 500 | Erreur interne du serveur |
| 503 | Fichier de priorisation indisponible |

## 8. Sécurité

Les mesures suivantes sont mises en œuvre :

- Utilisation du compte MySQL `analyste_ignevia` en lecture seule.
- Authentification par clé API.
- Stockage des secrets dans un fichier `.env` exclu de GitHub.
- Utilisation de requêtes SQL paramétrées.
- Validation des paramètres transmis par l'utilisateur.
- Restitution de données agrégées sans identifiants individuels.
- Exécution du serveur en environnement local.

Les fichiers de journalisation et les fichiers temporaires
du serveur sont également exclus du versionnement.

## 9. Organisation des fichiers

| Fichier | Fonction |
|---|---|
| `base.py` | Connexion MySQL et exécution des requêtes SQL |
| `main.py` | Définition des routes, authentification et calcul des indicateurs |
| `serveur.py` | Démarrage et arrêt du serveur Uvicorn |
| `README.md` | Documentation technique et utilisateur |

Le fichier `serveur.py` est adapté du kit pédagogique fourni
par DataSuits.

Les tests de fonctionnement et de sécurité sont documentés
dans le notebook `05_api.ipynb`.

---

[Retour à la présentation générale du projet](../README.md)