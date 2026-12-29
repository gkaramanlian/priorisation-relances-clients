# =====================================================
# PROJET IGNEVIA SOLUTIONS
# Automatisation du chargement de la base MySQL
# =====================================================

# 1. Importation des bibliothèques

import os
import pandas as pd
import logging
import sys

from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL


# 2. Configuration des chemins

PROCESSED = "../data/processed/"


# 3. Chargement des variables d'environnement

load_dotenv("../.env")


# 4. Configuration du journal d'exécution

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%d/%m/%Y %H:%M:%S",
    handlers=[
        logging.FileHandler("../chargement_base.log", encoding="utf-8"),
        logging.StreamHandler(sys.stdout)
    ],
    force=True
)

journal = logging.getLogger("chargement_base")

# =====================================================
# 5. Connexion à la base de données MySQL
# =====================================================

def connecter():

    """Crée le moteur de connexion à la base de pilotage."""

    url = URL.create(
        "mysql+pymysql",
        username=os.getenv("MYSQL_UTILISATEUR"),
        password=os.getenv("MYSQL_MOT_DE_PASSE"),
        host="localhost",
        port=3306,
        database="ignevia_pilotage"
    )

    moteur = create_engine(url)

    journal.info("Moteur de connexion MySQL créé.")

    return moteur

# =====================================================
# 6. Chargement des données préparées
# =====================================================

def charger():

    """Charge la balance enrichie et le calendrier."""

    # Lecture de la balance enrichie
    df_balance = pd.read_csv(
        PROCESSED + "balance_enrichie.csv",
        sep=";",
        encoding="utf-8-sig",
        dtype={
            "siren": str,
            "siret": str
        },
        parse_dates=[
            "periode",
            "date_document",
            "date_echeance",
            "date_signature",
            "date_desactivation",
            "date_creation_litige",
            "date_action_litige",
            "date_jugement",
            "date_radiation"
        ]
    )

    # Lecture du calendrier
    df_calendrier = pd.read_csv(
        PROCESSED + "calendrier.csv",
        sep=";",
        encoding="utf-8-sig"
    )

    # Journalisation du chargement
    journal.info(f"Balance enrichie : {len(df_balance)} lignes")
    journal.info(f"Calendrier : {len(df_calendrier)} lignes")

    return df_balance, df_calendrier

# =====================================================
# 7. Préparation des tables relationnelles
# =====================================================

def preparer_tables(df_balance, df_calendrier):

    """Décompose les données préparées en six tables relationnelles."""

    # Table entreprises
    df_entreprises = df_balance[[
        "siren",
        "raison_sociale",
        "client_public",
        "score_solvabilite"
    ]].drop_duplicates()

    # Table clients
    df_clients = df_balance[[
        "cms",
        "asw",
        "siren",
        "siret",
        "charge_recouvrement",
        "statut_compte",
        "type_client",
        "stop",
        "jugement",
        "date_jugement",
        "radiation",
        "date_radiation",
        "statut_juridique",
        "nb_factures_reglees_36m",
        "retard_moyen_36m_j",
        "taux_paiement_retard_36m_pct"
    ]].drop_duplicates()

    # Table contrats
    df_contrats = df_balance[[
        "contrat",
        "cms",
        "cle_programme",
        "date_signature",
        "frequence_annuelle",
        "statut_programme",
        "cause_desactivation",
        "date_desactivation",
        "valeur_contrat",
        "mode_facturation",
        "source_portfolio",
        "delai_reglement"
    ]].drop_duplicates()

    # Table créances
    df_creances = df_balance[[
        "piece",
        "contrat",
        "periode",
        "date_document",
        "date_echeance",
        "type_transaction",
        "montant_total",
        "montant_restant",
        "montant_non_echu",
        "montant_1_30",
        "montant_31_60",
        "montant_61_90",
        "montant_91_180",
        "montant_181_360",
        "montant_361_plus"
    ]].copy()

    # Table litiges
    df_litiges = df_balance[
        df_balance["numero_litige"].notna()
    ][[
        "numero_litige",
        "piece",
        "date_creation_litige",
        "date_action_litige",
        "motif_litige",
        "statut_litige",
        "litige_ouvert"
    ]].copy()

    # Regroupement des DataFrames dans un dictionnaire
    tables = {
        "entreprises": df_entreprises,
        "clients": df_clients,
        "contrats": df_contrats,
        "creances": df_creances,
        "litiges": df_litiges,
        "calendrier": df_calendrier
    }

    # Journalisation des volumes
    for nom, df in tables.items():
        journal.info(f"Table {nom} : {len(df)} lignes")

    return tables

# =====================================================
# 8. Actualisation des tables MySQL
# =====================================================

def alimenter(connexion, tables):

    """Actualise les données en respectant les clés étrangères."""

    # Vérification de la présence des données principales
    if tables["creances"].empty or tables["calendrier"].empty:
        raise ValueError("Données sources vides. Chargement annulé.")

    # Suppression des anciennes données
    connexion.execute(text("DELETE FROM litiges"))
    connexion.execute(text("DELETE FROM creances"))
    connexion.execute(text("DELETE FROM contrats"))
    connexion.execute(text("DELETE FROM clients"))
    connexion.execute(text("DELETE FROM entreprises"))
    connexion.execute(text("DELETE FROM calendrier"))

    journal.info("Anciennes données supprimées.")

    # Chargement des nouvelles données
    for nom, df in tables.items():

        df.to_sql(
            nom,
            connexion,
            if_exists="append",
            index=False
        )

        journal.info(f"Chargement de {nom} : {len(df)} lignes")

# =====================================================
# 9. Contrôle de l'intégrité des données
# =====================================================

def controler(connexion, tables):

    """Vérifie les volumes et la cohérence des montants comptables."""

    # Vérification du nombre de lignes de chaque table
    for nom, df in tables.items():

        resultat = pd.read_sql(
            f"SELECT COUNT(*) AS nombre FROM {nom}",
            connexion
        )

        nombre_mysql = resultat.iloc[0, 0]

        if nombre_mysql != len(df):
            raise ValueError(f"Écart de volume dans la table {nom}")

        journal.info(f"Contrôle OK : volume de la table {nom}")

    # Calcul des montants de référence dans Python
    encours_python = round(
        tables["creances"]["montant_restant"].sum(), 2
    )

    echu_python = round(
        tables["creances"]["montant_restant"].sum()
        - tables["creances"]["montant_non_echu"].sum(), 2
    )

    # Calcul des montants dans MySQL
    controle_montants = pd.read_sql("""
        SELECT
            SUM(montant_restant) AS encours_net,
            SUM(montant_restant)
            - SUM(montant_non_echu) AS echu_net
        FROM creances
    """, connexion)

    # Récupération des résultats SQL
    encours_mysql = round(controle_montants["encours_net"].iloc[0], 2)
    echu_mysql = round(controle_montants["echu_net"].iloc[0], 2)

    # Comparaison des encours
    if encours_mysql != encours_python:
        raise ValueError("Écart sur l'encours net.")

    journal.info(f"Contrôle OK : encours net = {encours_mysql}")

    # Comparaison des montants échus
    if echu_mysql != echu_python:
        raise ValueError("Écart sur l'échu net.")

    journal.info(f"Contrôle OK : échu net = {echu_mysql}")

    journal.info("Contrôles des volumes et des montants validés.")

# =====================================================
# 9.1. Vérification des données avant chargement
# =====================================================

def verifier_sources(tables):

    """Vérifie la conformité des données avant actualisation."""

    # Lecture de la balance initiale
    df_source = pd.read_csv(
        "../data/raw/sql_creances.csv",
        sep=";",
        encoding="utf-8-sig"
    )

    # Vérification du nombre de pièces
    if len(tables["creances"]) != len(df_source):
        raise ValueError("Écart de volume avec la balance initiale.")

    # Vérification de l'unicité des pièces
    if tables["creances"]["piece"].duplicated().sum() > 0:
        raise ValueError("Présence de pièces en doublon.")

    # Vérification de la présence des pièces initiales
    if (~df_source["Pièce"].isin(tables["creances"]["piece"])).any():
        raise ValueError("Pièces comptables manquantes.")

    # Vérification de l'encours net
    encours_source = round(df_source["Montant Restant"].sum(), 2)

    encours_prepare = round(
        tables["creances"]["montant_restant"].sum(), 2
    )

    if encours_source != encours_prepare:
        raise ValueError("Écart avec l'encours initial.")

    journal.info("Contrôle OK : données sources vérifiées.")

# =====================================================
# 10. Exécution du chargement
# =====================================================

def lancer():

    """Exécute les différentes étapes du chargement MySQL."""

    journal.info("Début du chargement de la base MySQL.")

    # Création du moteur de connexion
    moteur = connecter()

    try:

        # Lecture des fichiers préparés
        df_balance, df_calendrier = charger()

        # Préparation des tables relationnelles
        tables = preparer_tables(df_balance, df_calendrier)
        # Vérification des données avant actualisation
        verifier_sources(tables)

        # Actualisation et contrôle dans une même transaction
        with moteur.begin() as connexion:

            alimenter(connexion, tables)

            controler(connexion, tables)

        journal.info("Chargement de la base terminé avec succès.")

    except Exception as erreur:

        journal.error(f"Erreur lors du chargement : {erreur}")

        raise

    finally:

        moteur.dispose()


# Lancement du script
lancer()