# API Ignévia Solutions – Recouvrement clients

## 1. Présentation

Cette API REST permet de consulter les données agrégées
du portefeuille clients et le calendrier des jours ouvrés.

Elle est développée avec FastAPI et interroge la base MySQL
`ignevia_pilotage`.

Les réponses sont retournées au format JSON.

## 2. Prérequis

- Python
- MySQL
- FastAPI
- Uvicorn
- SQLAlchemy
- PyMySQL
- python-dotenv
- Requests

La base de données doit être créée et alimentée au préalable.

## 3. Configuration

Les variables suivantes doivent être renseignées dans le fichier
`.env` situé à la racine du projet.

| Variable | Description |
|---|---|
| MYSQL_ANALYSTE_UTILISATEUR | Identifiant MySQL en lecture seule |
| MYSQL_ANALYSTE_MOT_DE_PASSE | Mot de passe du compte analyste |
| API_CLE | Clé d'authentification de l'API |

La clé API est générée automatiquement lors de la première
exécution du notebook si elle est absente.

## 4. Démarrage du serveur

Ouvrir le notebook `notebooks/05_api.ipynb` et exécuter
les cellules de configuration jusqu'à l'appel de la fonction
`demarrer()`.

- Adresse locale : http://127.0.0.1:8000
- Documentation interactive : http://127.0.0.1:8000/docs

La fonction `arreter()` permet d'arrêter le serveur.

## 5. Authentification

Chaque requête vers les routes de consultation doit contenir
une clé API valide dans l'en-tête HTTP `X-API-Key`.

Depuis Swagger UI, le bouton Authorize permet de renseigner
cette clé.

## 6. Routes disponibles

| Méthode | Route | Paramètre | Description |
|---|---|---|---|
| GET | `/` | Aucun | Présentation de l'API |
| GET | `/portefeuille` | Aucun | Nombre de pièces, encours net, non-échu net et échu net |
| GET | `/calendrier/{annee}` | Année entière | Nombre de jours ouvrés par mois |

### Exemple de consultation

La route `/calendrier/2027` retourne le nombre de jours ouvrés
pour chacun des douze mois de l'année 2027.

Le calendrier disponible couvre les années 2026 à 2028.

## 7. Codes de réponse HTTP

| Code | Signification |
|---|---|
| 200 | Requête réussie |
| 401 | Clé API absente ou incorrecte |
| 404 | Ressource inexistante |
| 422 | Paramètre invalide |
| 500 | Erreur interne du serveur |

## 8. Sécurité

- Utilisation du compte MySQL `analyste_ignevia` en lecture seule.
- Authentification par clé API.
- Stockage des secrets dans un fichier `.env` exclu de GitHub.
- Utilisation de requêtes SQL paramétrées.
- Restitution de données agrégées sans identifiants individuels.
- Exécution du serveur en environnement local.

## 9. Organisation des fichiers

| Fichier | Fonction |
|---|---|
| `base.py` | Connexion MySQL et lecture des données |
| `main.py` | Définition des routes et authentification |
| `serveur.py` | Démarrage et arrêt du serveur Uvicorn |
| `README.md` | Documentation utilisateur |

Le script serveur.py est issu du kit pédagogique DataSuits.