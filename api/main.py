# Importation des bibliothèques
import os
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import APIKeyHeader

# Importation de la fonction de lecture SQL
from base import lire


# Récupération de la clé API
CLE_API = os.getenv("API_CLE")

# Définition de l'en-tête d'authentification
entete_cle = APIKeyHeader(name="X-API-Key", auto_error=False)


# Vérification de la clé API
def verifier_cle(cle: str = Depends(entete_cle)):

    if not CLE_API or cle != CLE_API:
        raise HTTPException(
            status_code=401,
            detail="Clé API absente ou incorrecte."
        )


# Création de l'API
app = FastAPI(
    title="API Ignevia Solutions",
    description="Consultation des données de recouvrement clients.",
    version="1.0",
    dependencies=[Depends(verifier_cle)]
)


# Route d'accueil
@app.get("/", summary="Accueil de l'API", tags=["Accueil"])
def accueil():

    return {
        "message": "Bienvenue sur l'API de recouvrement Ignevia Solutions",
        "version": "1.0"
    }

    # Route de consultation du portefeuille clients
@app.get(
    "/portefeuille",
    summary="Consulter le portefeuille clients",
    description="Retourne les principaux montants de la balance âgée.",
    tags=["Recouvrement"]
)
def portefeuille():

    resultat = lire("""
        SELECT
            COUNT(*) AS nombre_pieces,
            SUM(montant_restant) AS encours_net,
            SUM(montant_non_echu) AS non_echu_net,
            SUM(montant_restant) - SUM(montant_non_echu) AS echu_net
        FROM creances
    """)

    return resultat[0]

    # Route de consultation des jours ouvrés par année
@app.get(
    "/calendrier/{annee}",
    summary="Consulter les jours ouvrés",
    description="Retourne le nombre de jours ouvrés par mois pour une année donnée.",
    tags=["Calendrier"]
)
def calendrier(annee: int):

    resultat = lire("""
        SELECT
            annee,
            mois,
            nombre_jours_ouvres
        FROM calendrier
        WHERE annee = :annee
        ORDER BY mois
    """, annee=annee)

    # Vérification de l'existence de l'année demandée
    if not resultat:
        raise HTTPException(
            status_code=404,
            detail="Année indisponible dans le calendrier."
        )

    return resultat