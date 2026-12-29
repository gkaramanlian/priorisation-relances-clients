# Importation des bibliothèques
import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL


# Chargement des variables d'environnement
load_dotenv(Path(__file__).resolve().parent.parent / ".env")


# Configuration de la connexion MySQL en lecture seule
url = URL.create(
    "mysql+pymysql",
    username=os.getenv("MYSQL_ANALYSTE_UTILISATEUR"),
    password=os.getenv("MYSQL_ANALYSTE_MOT_DE_PASSE"),
    host="localhost",
    port=3306,
    database="ignevia_pilotage"
)


# Création du moteur de connexion
moteur = create_engine(url, pool_pre_ping=True)


# Fonction de lecture des données
def lire(requete, **parametres):

    """Exécute une requête SQL et renvoie une liste de dictionnaires."""

    with moteur.connect() as connexion:

        resultat = connexion.execute(text(requete), parametres)

        return [dict(ligne) for ligne in resultat.mappings()]